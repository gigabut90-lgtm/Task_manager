from datetime import datetime

def validate_task_title(title):
    title = title.strip()
    if len(title) == 0:
        print("Title cannot be empty.")
        return False
    return True

def validate_task_description(description):
    description = description.strip()
    if len(description) == 0:
        print("Description cannot be empty.")
        return False
    return True
    
def validate_due_date(due_date):
    due_date=due_date.strip()
    try:
        datetime.strptime(due_date, "%Y-%m-%d")       
        print(f"The due date {due_date} is valid")     
        return True
    except ValueError:
        print("Invalid date. Please use YYYY-MM-DD, e.g. 2026-12-20")  
        return False