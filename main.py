from task_manager import TaskManager
from analytics import ProductivityAnalytics

def pause():
    input("\nPress Enter to continue...")

def show_tasks(tasks):
    if not tasks:
        print("No tasks found."); return
    print(f"{'ID':<4} {'TASK':<25} {'CATEGORY':<13} {'PRIORITY':<8} {'DUE':<12} STATUS")
    print("-"*82)
    for t in tasks:
        print(f"{t['id']:<4} {t['title'][:23]:<25} {t['category'][:12]:<13} {t['priority']:<8} {t['due_date']:<12} {t['status']}")

def required(prompt):
    while True:
        v=input(prompt).strip()
        if v: return v
        print("Please enter a value.")

def main():
    manager=TaskManager()
    while True:
        print("\n"+"="*58+"\n    MARKD.-by rishxb | PRODUCTIVITY MANAGEMENT SYSTEM\n"+"="*58)
        print("1. Add task  2. View all tasks  3. Update task")
        print("4. Delete task  5. Search tasks  6. Productivity report")
        print("7. Generate charts  8. Exit")
        choice=input("\nChoose (1-8): ").strip()
        if choice=="1":
            try:
                task=manager.add_task(required("Task name: "),input("Description: ").strip(),
                    required("Category: "),required("Priority (High/Medium/Low): "),
                    required("Due date (YYYY-MM-DD): "),required("Status (Pending/In Progress/Completed): "))
                print(f"Added task #{task['id']}.")
            except ValueError as e: print("Input error:",e)
        elif choice=="2": show_tasks(manager.get_all_tasks())
        elif choice=="3":
            show_tasks(manager.get_all_tasks()); tid=input("Task ID: ").strip()
            t=manager.get_task(tid)
            if not t: print("Task not found.")
            else:
                changes={}
                for field in ["title","description","category","priority","due_date","status"]:
                    v=input(f"{field.replace('_',' ').title()} [{t[field]}]: ").strip()
                    if v: changes[field]=v
                try: manager.update_task(tid,**changes); print("Task updated.")
                except ValueError as e: print("Update error:",e)
        elif choice=="4":
            tid=input("Task ID to delete: ").strip()
            print("Deleted." if manager.delete_task(tid) else "Task not found.")
        elif choice=="5":
            q=required("Search text: "); show_tasks(manager.search_tasks(q))
        elif choice=="6":
            print(ProductivityAnalytics(manager.get_all_tasks()).text_report())
        elif choice=="7":
            try:
                for p in ProductivityAnalytics(manager.get_all_tasks()).generate_charts(): print("Created:",p)
            except RuntimeError as e: print(e)
        elif choice=="8":
            print("Your records are saved. Keep making progress!"); break
        else: print("Invalid choice. Enter a number from 1 to 8.")
        pause()

if __name__=="__main__": main()
