"""
Greetings, I am making a dice rolling game and trying to figure out how the game will work and so yeah that is where
I'm at:

1. the computer display it's greetings to the user
a. it'll print"Welcome to Dice Roller"

2. the user types the word 'Enter' to roll the dice

3. the computer then picks a random number out of a range of the numbers 1-6

4. the computer links the ascii art counterpart to the number chosen from the random pick and displays it

5/ the computer then ask if they want to rolll again (y/n)

6. if the answer is yes then the whole loop is repeated and question 1 and 2 are asked again
"""
import random


def rand_num_gen():
    # the function helps the computer then pick a random number out of a range of the numbers 1-6
    number = random.randint(1, 6)
    return number


def user_input_func():
    store = 0
    # the user types into the prompt,the input that is the word 'Enter' to roll the dice
    store = input("Type the word, 'Enter' to roll a dice: ").title()
    #  the computer links the ascii art counterpart to the number chosen from the random pick and displays it
    if store == "Enter":
        first_die_num = rand_num_gen()
        second_die_num = rand_num_gen()
        print(f"{dice_dict[first_die_num]}" + f"{dice_dict[second_die_num]}")
        print(f"The first number generated is {first_die_num}")
        print(f"The second number generated is {second_die_num}")
        stats_list.append(f"(num1:{first_die_num}, num2:{second_die_num})")
    else:
        print("\nWrong input given. please type 'Enter' to fulfill command\n")
    return store


chose_to_play = True
stats_list = []
dice_dict = {
    1: """
+-----------+
|           |
|     ●     |
|           |
+-----------+""",
    2: """
+-----------+
| ●         |
|           |
|         ● |
+-----------+""",
    3: """
+-----------+
| ●         |
|     ●     |
|         ● |
+-----------+ """,
    4: """
+-----------+
| ●       ● |
|           |
| ●       ● |
+-----------+ """,
    5: """
+-----------+
| ●       ● |
|     ●     |
| ●       ● |
+-----------+ """,
    6: """
+-----------+
| ●       ● |
| ●       ● |
| ●       ● |
+-----------+ """
}

# 1. the computer display it's greetings to the user
print("Welcome to Dice Roller")


while chose_to_play:
    user_input = user_input_func()
    try:
        play_again = input("\nWould you like to roll again? type 'y' or 'n': ").upper()
        if play_again == "N":
            chose_to_play = False
    except Exception as e:
        print(f"Error found! {e} determined")

print(stats_list)