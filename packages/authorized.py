import packages.validation

projectData = []

def create_project(email):
    projectData.append(email)
    title = input("Project title: ")
    if packages.validation.string_validation(title):
        if packages.validation.project_title_validation(title):
            print("Title is valid")
            projectData.append(title)
        else:
            raise ValueError("Title already exists")
    else:
        raise ValueError("Title is not valid")

    details = input("Project details: ")
    if packages.validation.string_validation(details):
        print("details is valid")
        projectData.append(details)
    else:
        raise ValueError("details is not valid")
    total_target = input("Total target: ")
    if packages.validation.integer_validation(total_target):
        print("Total target is valid")
        projectData.append(total_target)
    else:
        raise ValueError("Total target is not valid")

    start_time = input("Start time (YYYY-MM-DD): ")
    if packages.validation.date_validation(start_time):
        print("Start time is valid")
        projectData.append(start_time)
    else:
        raise ValueError("Start time is invalid")

    end_time = input("End time (YYYY-MM-DD): ")
    if packages.validation.date_validation(end_time):
        if packages.validation.date_comparison(start_time, end_time):
            print("end time is valid")
            projectData.append(end_time)
        else:
            raise ValueError("end time must be after start time")

    else:
        raise ValueError("end time is invalid")

    line_of_data = ":".join(projectData)
    print(line_of_data)
    try:
        file_obj = open("projects.txt", "a")
    except Exception as e:
        print(e)
    else:
        file_obj.write(line_of_data + "\n")
        file_obj.close()

def show_projects(auth_email):
    try:
        file_obj = open("projects.txt", "r")
        for line in file_obj:
            email, title, details, total_target, start_time, end_time = line.strip().split(":")
            if email == auth_email:
                print(line)
    except Exception as e:
        print(e)

def edit_project(auth_email):
    try:
        file_obj = open("projects.txt", "r+")
        lines = file_obj.readlines()
    except Exception as e:
        print(e)
    else:
        project_name = input("Enter the project title you want to edit: ")
        for i, line in enumerate(lines):
            email, title, details, total_target, start_time, end_time = line.strip().split(":")
            if email == auth_email and title == project_name:
                new_details = input("Enter new details (or press Enter to keep current): ")
                if new_details:
                    details = new_details
                new_total_target = input("Enter new total target (or press Enter to keep current): ")
                if new_total_target:
                    total_target = new_total_target
                new_start_time = input("Enter new start time (YYYY-MM-DD) (or press Enter to keep current): ")
                if new_start_time:
                    start_time = new_start_time
                new_end_time = input("Enter new end time (YYYY-MM-DD) (or press Enter to keep current): ")
                if new_end_time:
                    end_time = new_end_time

                lines[i] = f"{email}:{title}:{details}:{total_target}:{start_time}:{end_time}\n"
                file_obj.seek(0)
                file_obj.writelines(lines)
                file_obj.truncate()
                print("Project updated successfully.")
                break
        else:
            print("No project found for the given email or title.")
        file_obj.close()


def  delete_project(auth_email):
    try:
        file_obj = open("projects.txt", "r+")
        lines = file_obj.readlines()
    except Exception as e:
        print(e)
    else:
        project_name = input("Enter the project title you want to delete: ")
        for i, line in enumerate(lines):
            email, title, details, total_target, start_time, end_time = line.strip().split(":")
            if email == auth_email and title == project_name:
                del lines[i]
                file_obj.seek(0)
                file_obj.writelines(lines)
                file_obj.truncate()
                print("Project deleted successfully.")
                break
        else:
            print("No project found for the given email or title.")
        file_obj.close()

def  search_project(auth_email):
    search_date = input("Enter the search date (YYYY-MM-DD): ")
    try:
        file_obj = open("projects.txt", "r")
        for line in file_obj:
            email, title, details, total_target, start_time, end_time = line.strip().split(":")
            if email == auth_email and (start_time <= search_date <= end_time):
                print(line)
        else:
            print("No project found for the given email or date.")
        file_obj.close()
    except Exception as e:
        print(e)