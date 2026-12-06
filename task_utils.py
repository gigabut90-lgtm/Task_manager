from datetime import datetime

# Import validation functions
from task_manager import validation

# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date):
    if not validation.validate_task_title(title):
        return                                   # bad title, so stop and don't add anything
    if not validation.validate_due_date(due_date):   # bad date, so stop and don't add anything
        return
    if not validation.validate_task_description(description): #bad description, so stop execution
        return                                 
    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False                       # every new task starts as not done
    }

    tasks.append(task)
    print("Task added successfully!")
    
# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if index<0 or index >= len(tasks):   #Checks if index valid
        print("invalid input")
        return
    task=tasks[index]  #geting the value of the index 
    task["completed"] = True #changing the value of the  comple to true 
    print("Task marked as complete!")
    
# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    for task in tasks:
        if task["completed"] == False:
            print(f"Title: {task['title']} | Description: {task['description']} | Due: {task['due_date']}")

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
   
    if len(tasks) == 0:
        progress = 0
        return progress

  
    completed_count = 0
    for task in tasks:
        if task["completed"] == True:
            completed_count += 1

  
    progress = (completed_count / len(tasks)) * 100
    return progress