import json

class TodoApp:
    def __init__(self, filename ="tasks.json"):
        self.filename = filename 
        self.tasks = self.load_tasks()

    def load_tasks(self):
        try : 
            with open(self.filename ,"r") as f:
                return json.load(f)
        except FileNotFoundError:
            return []
    
    def save_tasks(self):
        with open (self.filename,"w")as f:
            json.dump(self.tasks,f,indent=2)

    def add_task(self,task):
        self.tasks.append({"task": task ,"done":False})
        self.save_tasks()
        print(f"Task '{task}' added!")

    def list_tasks(self):
        for i ,t in enumerate(self.tasks,1):
            status ="✅" if t["done"] else "❌"
            print (f"{i}.{t['task']}[{status}]")

    def mark_done(self,index):
        if 0 <= index< len(self.tasks):
            self.tasks[index]["done"]= True 
            self.save_tasks()
            print(f"Task{index+1} marked as done !")

            