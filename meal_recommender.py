'''
Landon Pack
IS-303 - A02

Meal Recommender
This program will suggest a meal based on the time of day, dietary preference, and budget

Inputs:
-Name
-Time of day (Breakfast, Lunch, Dinner)
-Dietary preferance (vegetarian, vegan, none)
-Budget in dollars

Processes:
-Input validation or time of day, dietary preferance and budget
-categorize the users budget into one of the following categories (low, medium, or high)
-Determines a list of meals that the user can eat based on their preferances
-Run a loop to create a list of recommended meals

Outputs:
-Output a report listing the users name, budget, dietary preferancy, and a list of meals that the user 
 would like based on the time of day.
- Error messages for if an unexpected input is entered
'''

# inputs
name = input("What is your name?: ")
time_of_day = input("What time of day is it? (Breakfast, Lunch, or Dinner): ").lower()
dietary_preferance = input("Do you have a dietary preferance? (Vegetarian, Vegan, None): ").lower()
budget = input("What is your budget in dollars?: ").lower()

# Processes

ready_to_process = True

# input validation for time of day
valid_times = ["breakfast", "lunch", "dinner"]
time_is_valid = False
if time_of_day in valid_times:
    time_is_valid = True

# Input validation for dietary preferance
valid_diet = ["vegetarian", "vegan", "none"]
diet_is_valid = False
if dietary_preferance in valid_diet:
    diet_is_valid = True

# categorize the users budget
def categorize_budget(budget):
    if budget <= 10:
        return "low"
    elif budget <=50:
        return "medium"
    else:
        return "high"
    
budget_category = None

# Input validation for budget
budget_is_valid = False
if budget.isdigit():
    budget = int(budget)
    budget_is_valid = True

if budget_is_valid:
     budget_category = categorize_budget(budget)




# meal database
meals = [
    {
        "name": "Pancakes",
        "time": "breakfast",
        "diet": "vegetarian",
        "budget": "low"
    },
    {
        "name": "Oatmeal Bowl",
        "time": "breakfast",
        "diet": "vegan",
        "budget": "low"
    },
    {
        "name": "Chicken Salad",
        "time": "lunch",
        "diet": "none",
        "budget": "medium"
    },
    {
        "name": "Steak Dinner",
        "time": "dinner",
        "diet": "none",
        "budget": "high"
    },
    {
        "name": "Veggie Stir Fry",
        "time": "dinner",
        "diet": "vegan",
        "budget": "medium"
    },
    {
        "name": "Greek Yogurt Parfait",
        "time": "breakfast",
        "diet": "vegetarian",
        "budget": "medium"
    },
    {
        "name": "Avocado Toast",
        "time": "breakfast",
        "diet": "vegan",
        "budget": "low"
    },
    {
        "name": "Bacon and Eggs",
        "time": "breakfast",
        "diet": "none",
        "budget": "medium"
    },

    {
        "name": "Caprese Sandwich",
        "time": "lunch",
        "diet": "vegetarian",
        "budget": "low"
    },
    {
        "name": "Quinoa Buddha Bowl",
        "time": "lunch",
        "diet": "vegan",
        "budget": "medium"
    },
    {
        "name": "Turkey Club Sandwich",
        "time": "lunch",
        "diet": "none",
        "budget": "medium"
    },
    {
        "name": "Margherita Pizza",
        "time": "dinner",
        "diet": "vegetarian",
        "budget": "medium"
    },
    {
        "name": "Lentil Curry",
        "time": "dinner",
        "diet": "vegan",
        "budget": "low"
    },
    {
        "name": "Grilled Steak with Potatoes",
        "time": "dinner",
        "diet": "none",
        "budget": "high"
    }
]

recommended_meals = []

if time_is_valid and diet_is_valid and budget_is_valid:

    for meal in meals:
        if (
            meal["time"] == time_of_day and
            meal["diet"] == dietary_preferance and
            meal["budget"] == budget_category
        ):
            recommended_meals.append(meal["name"])



ready_to_process = True

# outputs (validation errors)
if budget_is_valid == False:
    print("Error: You inputted an unexpected budget. Please enter a positive whole number")
    ready_to_process = False

if time_is_valid == False:
    print("Error: You entered an unexpected time of day. Please enter Breakfast, Lunch, or Dinner")
    ready_to_process = False

if diet_is_valid == False:
    print("Error: You entered an unexpected diet. Please enter Vegetarian, Vegan, or None")
    ready_to_process = False


recommended_meals = []

if ready_to_process and budget_category is not None:

    for meal in meals:
        if (
            meal["time"] == time_of_day and
            meal["diet"] == dietary_preferance and
            meal["budget"] == budget_category
        ):
            recommended_meals.append(meal["name"])


# outputs
if ready_to_process:

    if time_of_day == "breakfast":
        print(f"\nGood morning {name}! Let's find you a great breakfast.")
    elif time_of_day == "lunch":
        print(f"\nGood afternoon {name}! Here are some lunch options for you.")
    elif time_of_day == "dinner":
        print(f"\nGood evening {name}! Let's find you a dinner option.")

    print("\n--- Recommended Meals ---")
    print(f"Based on your preferences, here are meals you can eat:")
    print("Time:", time_of_day)
    print("Diet:", dietary_preferance)
    print("Budget Category:", budget_category)

    if len(recommended_meals) > 0:
        print("\nHere are your recommended meals:")
        for meal in recommended_meals:
            print("-", meal)
    else:
        print("\nNo meals match your preferences.")