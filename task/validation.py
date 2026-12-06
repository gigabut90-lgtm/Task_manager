from datetime import datetime

def validate_task_title(title):
    title = title.strip()
    if title == "" or len(title)<3:
        print("Invalid title")
        return False
    else:
        print(f"The title {title} is valid")
        return True
    
def validate_task_description(description):
    if description == "" or len(description)<30:
        print("Description invalid")
        return False
    else:
        print("The description is valid")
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