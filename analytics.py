from pathlib import Path

class ProductivityAnalytics:
    def __init__(self,tasks):
        try: import pandas as pd
        except ImportError as e: raise RuntimeError("Install dependencies: pip install -r requirements.txt") from e
        self.pd=pd; self.df=pd.DataFrame(tasks)

    def metrics(self):
        total=len(self.df)
        if not total: return {"total":0,"completed":0,"pending":0,"in_progress":0,"rate":0.0,"categories":{},"priorities":{"High":0,"Medium":0,"Low":0}}
        s=self.df["status"].value_counts(); done=int(s.get("Completed",0)); pending=int(s.get("Pending",0)); progress=int(s.get("In Progress",0))
        return {"total":total,"completed":done,"pending":pending,"in_progress":progress,"rate":round(done/total*100,1),
                "categories":self.df["category"].value_counts().sort_index().to_dict(),
                "priorities":self.df["priority"].value_counts().reindex(["High","Medium","Low"],fill_value=0).to_dict()}

    def text_report(self):
        m=self.metrics()
        out=["="*43,"       MARKD PRODUCTIVITY REPORT","="*43,
             f"Total tasks          : {m['total']}",f"Completed tasks      : {m['completed']}",
             f"Pending tasks        : {m['pending']}",f"In progress          : {m['in_progress']}",
             f"Completion rate      : {m['rate']}%","","Category-wise tasks:"]
        out += [f"  {k:<18}: {v}" for k,v in m["categories"].items()]
        out += ["","Priority distribution:"]+[f"  {k:<18}: {v}" for k,v in m["priorities"].items()]
        out.append("="*43); return "\n".join(out)

    def generate_charts(self,output_dir="charts"):
        try:
            import matplotlib
            matplotlib.use("Agg")
            import matplotlib.pyplot as plt
        except ImportError as e: raise RuntimeError("Install dependencies: pip install -r requirements.txt") from e
        out=Path(output_dir); out.mkdir(parents=True,exist_ok=True); m=self.metrics(); paths=[]
        fig,ax=plt.subplots(figsize=(7,5)); vals=[m["completed"],m["pending"]+m["in_progress"]]
        if sum(vals): ax.pie(vals,labels=["Completed","Not completed"],autopct="%1.1f%%",startangle=90,colors=["#b99a58","#343831"])
        else: ax.text(.5,.5,"No task records yet",ha="center",va="center")
        ax.set_title("Task Completion Overview"); fig.tight_layout()
        p=out/"completion_overview.png"; fig.savefig(p,dpi=160); plt.close(fig); paths.append(str(p))
        for key,title,filename,colors in [
            ("categories","Tasks by Category","category_analysis.png","#b99a58"),
            ("priorities","Tasks by Priority","priority_analysis.png",["#9a7750","#b99a58","#8c9b7e"])]:
            fig,ax=plt.subplots(figsize=(7,5)); data=m[key]
            bars=ax.bar(list(data),list(data.values()),color=colors); ax.bar_label(bars,padding=3)
            ax.set_title(title); ax.set_ylabel("Number of tasks"); ax.grid(axis="y",alpha=.2); fig.tight_layout()
            p=out/filename; fig.savefig(p,dpi=160); plt.close(fig); paths.append(str(p))
        return paths
