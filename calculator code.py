from tkinter import *  # importing the tkinter module and all its classes


# ---------------------------- FUNCTIONS ------------------------------- #


def press_btn(btn):
    """This press button function takes a parameter which depends on the specific button pressed by the user
    and inputs it to display in the calculator"""
    input_entry.insert(END, btn)


def clear_btn():
    """This is a function that clears all the values displayed by the press_btn function on the calculator
    it can be used by the buttons; Clear and Ans."""
    input_entry.delete(0, END)


def operator_func(current_result, num, operator):
    if operator == "+":
        return current_result + num
    elif operator == "-":
        return current_result - num
    elif operator == "*":
        return current_result * num
    elif operator == "/":
        if num != 0:
            return current_result / num
        else:
            return "Error"  # Handle divisi on by zero
    return current_result


def calculate():
    """This is the function responsible for performing the mechanism or logic of taking in the input
    from the interface or entrty widget then processing it before displaying the result from the process."""
    list_of_op = ["+", "-", "/", "*"]
    answer = 0
    current_number = ""
    operator_value = "+"
    calculation = input_entry.get()
    # answer = eval(calculation) - second way of calculating the operations and values

    for lexicon in calculation:
        if lexicon.isdigit() or lexicon == ".":  # Now it accepts digits AND decimal points
            current_number += lexicon
        elif lexicon in list_of_op:
            number = float(current_number)  # This turns "3.5" into 3
            current_number = ""
            answer = operator_func(num=number, operator=operator_value, current_result=answer)
            operator_value = lexicon

    # Handle the final number
    if current_number:
        number = float(current_number)
        answer = operator_func(num=number, operator=operator_value, current_result=answer)

    input_entry.delete(0, END)
    input_entry.insert(0, f"{answer}")


# ---------------------------- UI SET UP ------------------------------- #

window = Tk()  # creates a window which will show the calculator
window.title("Calculator")
# window.geometry("600x200")
# window.minsize(width=325, height=280)
window.grid_rowconfigure(0, weight=1)
window.grid_rowconfigure(0, weight=1)

# it is used to store all the buttons that will be shown in the calculator and will be passed into the press_btn func
cal_buttns = ["Clear", "/", 7, 8, 9, "*", 4, 5, 6, "-", 1, 2, 3, "+", 0, ".", "Ans"]

input_entry = Entry(width=8, font=("Arial", 20), bd=5, relief="groove")
input_entry.grid(column=0, row=0, columnspan=4, sticky="ew", ipady=15)

clear_label = Button(text=f"{cal_buttns[0]}", width=10, height=5, command=clear_btn)
clear_label.grid(column=0, row=1, columnspan=3, sticky="ew")

divide_button = Button(text=f"{cal_buttns[1]}", width=10, height=5, command=lambda: press_btn(cal_buttns[1]))
divide_button.grid(column=3, row=1)

seven_button = Button(text=f"{cal_buttns[2]}", width=10, height=5, command=lambda: press_btn(cal_buttns[2]))
seven_button.grid(column=0, row=2)

eight_button = Button(text=f"{cal_buttns[3]}", width=10, height=5, command=lambda: press_btn(cal_buttns[3]))
eight_button.grid(column=1, row=2)

nine_button = Button(text=f"{cal_buttns[4]}", width=10, height=5, command=lambda: press_btn(cal_buttns[4]))
nine_button.grid(column=2, row=2)

multiply_button = Button(text=f"{cal_buttns[5]}", width=10, height=5, command=lambda: press_btn(cal_buttns[5]))
multiply_button.grid(column=3, row=2)

four_button = Button(text=f"{cal_buttns[6]}", width=10, height=5, command=lambda: press_btn(cal_buttns[6]))
four_button.grid(column=0, row=3)

five_button = Button(text=f"{cal_buttns[7]}", width=10, height=5, command=lambda: press_btn(cal_buttns[7]))
five_button.grid(column=1, row=3)

six_button = Button(text=f"{cal_buttns[8]}", width=10, height=5, command=lambda: press_btn(cal_buttns[8]))
six_button.grid(column=2, row=3)

minus_button = Button(text=f"{cal_buttns[9]}", width=10, height=5, command=lambda: press_btn(cal_buttns[9]))
minus_button.grid(column=3, row=3)

one_button = Button(text=f"{cal_buttns[10]}", width=10, height=5, command=lambda: press_btn(cal_buttns[10]))
one_button.grid(column=0, row=4)

two_button = Button(text=f"{cal_buttns[11]}", width=10, height=5, command=lambda: press_btn(cal_buttns[11]))
two_button.grid(column=1, row=4)

three_button = Button(text=f"{cal_buttns[12]}", width=10, height=5, command=lambda: press_btn(cal_buttns[12]))
three_button.grid(column=2, row=4)

add_button = Button(text=f"{cal_buttns[13]}", width=10, height=5, command=lambda: press_btn(cal_buttns[13]))
add_button.grid(column=3, row=4)

zero_button = Button(text=f"{cal_buttns[14]}", width=10, height=5, command=lambda: press_btn(cal_buttns[14]))
zero_button.grid(column=0, row=5, columnspan=2, sticky="ew")

point_button = Button(text=f"{cal_buttns[15]}", width=10, height=5, command=lambda: press_btn(cal_buttns[15]))
point_button.grid(column=2, row=5)

ans_button = Button(text=f"{cal_buttns[16]}", width=10, height=5, command=calculate)
ans_button.grid(column=3, row=5)

window.mainloop()
