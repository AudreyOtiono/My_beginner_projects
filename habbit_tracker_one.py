import json

print("Welcome to Audrey's habit tracker 1.0")

habit_input = input("\nHello, please type in the habit you would like me to keep track of: ").title()
print(f"Habit that I stored was the habit: {habit_input}")

# THIS THE ADDING OF MANY HABITS SECTION STILL VERY MUCH UNFINISHED
# habit_container = []
# wants_habit = True
# while wants_habit:
#   habit_input = input("\nHello, please type in the habit you would like me to keep track of: ").title()     # habit_container.append(habit_input)
    # add_habit = input("Would like to add another habit?: type 'y' or 'n': ").title()
    # if add_habit == "N":
    #     wants_habit = False
    # elif add_habit != "Y" and add_habit != 'N':
    #     print("Command inputted does not exist, please try again.")
#
# print(habit_container)

# THIS IS THE STORAGE AREA STILL IN PROGRESS
habit_dic = {"habit_name": habit_input} # This is the only attribute we have of the habit inputted.

with open("habit_stored.json", "a") as json_file: #This function only tests if we can store a habit to json file.
    json.dump(habit_dic, json_file, indent=4)
