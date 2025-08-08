import packages.validation
userRegistrationData = []

def registration():
    first_name = input("Enter your first name: ")
    if packages.validation.string_validation(first_name):
        print("first name is valid")
        userRegistrationData.append(first_name)
    else:
        raise ValueError("first name is not valid")


    last_name = input("Enter your last name: ")
    if packages.validation.string_validation(last_name):
        print("last name is valid")
        userRegistrationData.append(last_name)
    else:
        raise ValueError("last name is not valid")

    email = input("Enter your email: ")
    if packages.validation.email_validation(email):
        print("email is valid")
        userRegistrationData.append(email)
    else:
        raise ValueError("email is invalid")

    password = input("Enter your password: ")
    password_confirmation = input("Enter your password confirmation: ")
    if packages.validation.password_confirmation(password, password_confirmation):
        print("password is valid")
        userRegistrationData.append(password)
    else:
        raise ValueError("password is not valid")

    phone_number = input("Enter your phone number: ")
    if packages.validation.phone_number_validation(phone_number):
        print("phone number is valid")
        userRegistrationData.append(phone_number)
    else:
        raise ValueError("phone number is not valid")
    line_of_data = ":".join(userRegistrationData)
    print(line_of_data)

    try:
        file_obj = open("data.txt", "a")
    except Exception as e:
        print(e)
    else:
        file_obj.write(line_of_data + "\n")
        file_obj.close()
    print("you SignUp Successfully")


def login():
    login_email = input("Enter your email: ")
    if packages.validation.email_validation(login_email):
        print("Email is valid")
    else:
        raise ValueError("Email is invalid")

    login_password = input("Enter your password: ")

    file = None
    try:
        file = open("data.txt", "r")
        for line in file:
            firstname, lastname, email, password, phone = line.strip().split(":")

            if email == login_email:
                if password == login_password:
                    print("Login successful")
                    return login_email
                else:
                    raise ValueError("Login password is incorrect")
        else:
            raise ValueError("Login Email is incorrect")
    except Exception as e:
        print("An error occurred:", e)
    finally:
            file.close()