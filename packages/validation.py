import re
from datetime import datetime
def string_validation(string):
    empty_string = ""
    if string.strip() == empty_string:
        return False
    else:
        return True

def integer_validation(value):
    try:
        int(value)
        if int(value) > 0:
            return True
        else:
            return False
    except ValueError:
        return False

def password_confirmation(password, confirm_password):
    if password == confirm_password:
        return True
    else:
        return False

def email_validation(email):
    email_regex = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    if re.fullmatch(email_regex, email):
        return True
    else:
        return False

def phone_number_validation(phone_number):
    phone_number_regex = r"^01[0125][0-9]{8}$"
    if phone_number.isdigit():
        if re.fullmatch(phone_number_regex, phone_number):
            return True
        else:
            return False
    else:
        return False

def date_validation(date_str):
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")

def date_comparison(start_date,end_date):
    start = datetime.strptime(start_date, '%Y-%m-%d')
    end = datetime.strptime(end_date, '%Y-%m-%d')
    if start < end:
        return True
    else:
        return False

def project_title_validation(title):
    try:
        file_obj = open("projects.txt", "r")
        for line in file_obj:
            email, project_title, details, total_target, start_time, end_time = line.strip().split(":")
            if title == project_title:
                return False
        return True
    except Exception as e:
        print(f"Error reading projects file: {e}")