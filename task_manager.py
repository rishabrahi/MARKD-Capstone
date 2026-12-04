import csv, json
from pathlib import Path
from datetime import datetime

BASE=Path(__file__).parent
DATA=BASE/"data"
FIELDS=["id","title","description","category","priority","due_date","status","created_at","completed_at"]
PRIORITIES={"High","Medium","Low"}
STATUSES={"Pending","In Progress","Completed"}

class TaskManager:
    def __init__(self,storage="csv"):
        if storage not in ("csv","json"): raise ValueError("Storage must be csv or json.")
        self.storage=storage
        self.path=DATA/("tasks.csv" if storage=="csv" else "tasks.json")
        DATA.mkdir(exist_ok=True)
        if not self.path.exists(): self._save([])

    def _load(self):
        try:
            if self.storage=="json":
                with self.path.open(encoding="utf-8") as f: data=json.load(f)
                if not isinstance(data,list): raise ValueError("JSON file must contain a list.")
            else:
                with self.path.open(newline="",encoding="utf-8") as f: data=list(csv.DictReader(f))
            for item in data:
                if any(k not in item for k in FIELDS): raise ValueError("A task record is missing required fields.")
            return data
        except FileNotFoundError:
            self._save([]); return []
        except (json.JSONDecodeError,csv.Error) as e: raise ValueError(f"Invalid task file: {e}") from e

    def _save(self,tasks):
        self.path.parent.mkdir(exist_ok=True)
        if self.storage=="json":
            with self.path.open("w",encoding="utf-8") as f: json.dump(tasks,f,indent=4)
        else:
            with self.path.open("w",newline="",encoding="utf-8") as f:
                w=csv.DictWriter(f,fieldnames=FIELDS); w.writeheader(); w.writerows(tasks)

    @staticmethod
    def validate(title,category,priority,due_date,status):
        if not title.strip(): raise ValueError("Task name cannot be empty.")
        if not category.strip(): raise ValueError("Category cannot be empty.")
        if priority not in PRIORITIES: raise ValueError("Priority must be High, Medium, or Low.")
        if status not in STATUSES: raise ValueError("Status must be Pending, In Progress, or Completed.")
        try: datetime.strptime(due_date,"%Y-%m-%d")
        except ValueError as e: raise ValueError("Date must use YYYY-MM-DD and be a valid date.") from e

    def get_all_tasks(self): return self._load()
    def get_task(self,task_id): return next((t for t in self._load() if t["id"]==str(task_id)),None)

    def add_task(self,title,description,category,priority,due_date,status="Pending"):
        priority,status=priority.title(),status.title()
        self.validate(title,category,priority,due_date,status)
        tasks=self._load(); tid=str(max([int(t["id"]) for t in tasks],default=0)+1)
        now=datetime.now().isoformat(timespec="seconds")
        task={"id":tid,"title":title.strip(),"description":description.strip(),"category":category.strip().title(),
              "priority":priority,"due_date":due_date,"status":status,"created_at":now,
              "completed_at":now if status=="Completed" else ""}
        tasks.append(task); self._save(tasks); return task

    def update_task(self,task_id,**updates):
        tasks=self._load()
        for task in tasks:
            if task["id"]==str(task_id):
                new={**task,**updates}; new["priority"]=new["priority"].title(); new["status"]=new["status"].title()
                self.validate(new["title"],new["category"],new["priority"],new["due_date"],new["status"])
                if new["status"]=="Completed" and not task["completed_at"]: new["completed_at"]=datetime.now().isoformat(timespec="seconds")
                if new["status"]!="Completed": new["completed_at"]=""
                task.update(new); self._save(tasks); return task
        return None

    def delete_task(self,task_id):
        tasks=self._load(); remaining=[t for t in tasks if t["id"]!=str(task_id)]
        if len(tasks)==len(remaining): return False
        self._save(remaining); return True

    def search_tasks(self,query):
        q=query.casefold()
        return [t for t in self._load() if q in t["title"].casefold() or q in t["category"].casefold() or q in t["description"].casefold()]
