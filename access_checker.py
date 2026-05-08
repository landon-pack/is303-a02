'''
Landon Pack
IS-303 - A02

Access Checker
This program will determine the level of access that a user has based on their role and clearance in a company

Inputs:
- Name
- Role
- Clearance Level
- Time of day

Processes:
- Input validation on the clearance level to make sure that it is a digit and is between 1 and 5
- Input validation on the role to make sure that it is either "Visitor, "Employee", or "Admin"
- Determine the level of access based on the role and clearance level using if statements

Outputs:
- printed statement that tells the user their name and their level of access based on their role and clearance level
- Error messages for each input validation that is triggered




'''

# Inputs

name = input("Please enter your name: ")
role = input("Please enter your role (Visitor, Admin, Employee): ").lower()
clearance_level = input("Please enter your clearance level (1-5): ")
time_of_day = input("Please enter the time of day (Morning, Afternoon, Night): ").lower()

# processes


# Input validation for clearance level
clearance_level_is_valid = clearance_level.isdigit()
if clearance_level_is_valid == True:
    clearance_level = int(clearance_level)
clearance_level_reasonable = False
if clearance_level_is_valid == True and (clearance_level >= 1 and clearance_level <= 5):
    clearance_level_reasonable = True


# Input validation for role
valid_roles = ["visitor", "employee", "admin"]
role_is_valid = False
if role in valid_roles:
    role_is_valid = True
# Input validation for time of day
valid_times = ["morning", "afternoon", "night"]
time_is_valid = False
if time_of_day in valid_times:
    time_is_valid = True

can_enter = False
access_level = ""

ready_to_process = True

# Output
if role_is_valid == False:
    print("Invalid role. Please enter Visitor, Employee, or Admin.")
    ready_to_process = False

if clearance_level_reasonable == False:
    print("You entered an unexpected value. Please enter a number between 1 and 5.")
    ready_to_process = False
if clearance_level_is_valid == False:
    print("Invalid clearance level. Please ensure you entered a number between 1 and 5.")
    ready_to_process = False

if time_is_valid == False:
    print("Invalid time of day. Please enter Morning, Afternoon, or Night.")
    ready_to_process = False

    # Determine level of access
if role_is_valid == True and clearance_level_reasonable == True and time_is_valid == True:
    if role == "visitor" and clearance_level <= 2:
        access_level = "Low"
        can_enter = True
        if time_of_day == "night":
            can_enter = False
    elif role == "employee" and clearance_level <= 3:
        access_level = "Medium"
        can_enter = True
        if time_of_day == "night":
            can_enter = False
    elif role == "admin" and clearance_level <= 5:
        access_level = "High"
        can_enter = True
    else:
        access_level = "No Access"


# output
    

    
if ready_to_process == True: 
    print(f"{name}, your role is {role} and your access level is: {access_level}\n"
      f"The current time of day is {time_of_day}.")
    if can_enter == False:
        print("You do not have access to enter the building at this time.")
    if can_enter == True:
        print("You have access to enter the building at this time. Enjoy your day!")
    
