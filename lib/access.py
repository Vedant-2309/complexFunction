from datetime import datetime, date

AGE_LIMIT = 16

def date_of_birth(dateString):
    return datetime.strptime(dateString, "%Y-%m-%d").date()

def calculate_age(dob):
    today = date.today()

    age = today.year - dob.year

    if (today.month, today.day) < (dob.month, dob.day):
        age -= 1
    
    return age

def access_message(dateString):
    dob = date_of_birth(dateString)
    age = calculate_age(dob)

    if age < AGE_LIMIT:
        return f"Access denied. You are {age} years old. Required age is {AGE_LIMIT}."
    
    return "Access granted."