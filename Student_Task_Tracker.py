import json
from datetime import datetime
import random
import os

class Task:
   def __init__(self, title, description, created_at,task_id): 
         self.title = title 
         self.description = description 
         self.created_at = created_at
         self.task_id=task_id

class TaskManager:
   def __init__(self):
         self.tasks_store=[]
   def add_task(self):
         try:
            task_title=input("Task Title: ").strip()
            Task_Description=input("Description: ").strip()
            created_at=datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            while True:
               task_id=random.randint(1,10000)
               duplicate= False
               for ts in self.tasks_store:
                  if ts.task_id == task_id:
                     duplicate=True
                     break
               if not duplicate:
                  break
               
            task=Task(task_title,Task_Description,created_at,task_id)
            self.tasks_store.append(task)
            print("__Task added successfully__\n")
         except Exception as e:
            print(f"adding task error: {e}")

   def view_tasks(self):
         if not self.tasks_store:
            print("__NO TASK FOUND__")
            return
         print("\n----- All Tasks -----")
         for ta in self.tasks_store:
               print(f"task id: {ta.task_id}")
               print(f"title: {ta.title}")
               print(f"description: {ta.description}")
               print(f"created_at: {ta.created_at}\n")
            
      
            
   def update_task(self):
         if not self.tasks_store:
            print("--there is no task to update--hehehe")
            return
         print("....all task....\n")
         for t in self.tasks_store:
            print(f"task id: {t.task_id}")
            print(f"title: {t.title}")
            print(f"description: {t.description}")
            print(f"created_at: {t.created_at}\n")

         try:
             task_id=int(input("enter task id to updte task: "))  
         except ValueError:
             print("invalid id!")  
             return
         for task in self.tasks_store:
            if task.task_id==task_id:
                 new_title = input("Enter new title: ")
                 new_description = input("Enter new description : ")
                 if new_title.strip():
                    task.title = new_title
                 if new_description.strip():
                    task.description = new_description

                 print("__Task updated successfully!__\n")
                 return

         print("Task ID not found.\n")
                

      
   def delete_task(self):
      if not self.tasks_store:
           print("There is no task to be deleted")
           return
      print("___View all task___")
      for deltask in self.tasks_store:
            print(f"task id: {deltask.task_id}")
            print(f"title: {deltask.title}")
            print(f"description: {deltask.description}")
            print(f"created_at: {deltask.created_at}\n")
      try:
          task_id=int(input("enter task id to delete your task : "))
      except ValueError:
            print("invalid input")  
            return 
      for td in self.tasks_store:
          if td.task_id==task_id:
              self.tasks_store.remove(td)
              print("\n---Task deleted successfully!---\n")
              return
      print("task not found")
         
  

   def save_to_file(self,file_path="nahin.json"):
      try:
            data_list=[]
            for t in self.tasks_store:
               data_list.append({
                "id": t.task_id,
                "title": t.title,
                "description": t.description,
                "created_at": t.created_at
               })
            with open(file_path,"w") as file:
                  json.dump(data_list,file,indent=4)

            print("saved successfully to json  file!")   
      except Exception as e:
          print("error occured",e)



   def load_from_file(self, file_path):
         if not os.path.exists(file_path):
            with open(file_path, "w") as file:
                  json.dump([], file, indent=2)
         try:
            with open(file_path, "r") as file:
                  data = json.load(file)
                  self.tasks_store = []  
                  for d in data:
                     task = Task(d["title"], d["description"], d["created_at"], d["id"])
                     self.tasks_store.append(task)
         except json.JSONDecodeError:
            print("Warning: tasks file is corrupted. Starting with empty list.")
            self.tasks_store = []



   def show_menu(self):
         print("===== Student Task Tracker ===== ")
         print("----choose a option from below----")
         print("1. Add New Task")
         print("2. View All Tasks")
         print("3. update tasks ")
         print("4. delete tasks ")
         print("5. Exit from the program ")

TM=TaskManager()
TM.load_from_file("nahin.json")
try:
   while True:
      TM.show_menu()
      try:
         choice=input("\nEnter your choice from 1-5: ")
         if not choice.isdigit():
            print("Numbers only,Try again\n")
            continue
         choice=int(choice)
         if choice<0 or choice>5:
            print("Please enter a valid option from (1-5)\n")
            continue
         if choice==5:
            print("Exiting from the Task Tracker, Goodbye")
            break  

         elif choice==1:
            TM.add_task()
         elif choice==2:
            TM.view_tasks()
         elif choice==3:
            TM.update_task() 
         elif choice==4:
            TM.delete_task() 
         else:
            print("invalid choice ,please try again")          
      except Exception as e:
         print(f"unexpected error:{e}")
finally:
   TM.save_to_file("nahin.json")
   print("thank you for using the Student Task Tracker Application\n")
