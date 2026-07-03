import tkinter as tk
from tkinter import ttk


root = tk.Tk()
root.geometry("500x500")
root.title("Calculator")


root.resizable(False,False)

for col in range(4):
    root.grid_columnconfigure(col,weight = 1)
for i in range(7):
    root.grid_rowconfigure(i, weight=1)

#setting my background as black
root.configure(bg = "#000000")

#defining colors
neon_pink = "#FF007F"
neon_cyan = "#00FFFF"
neon_green = "#39FF14"
neon_yellow = "#FFFF33"
grey = "#808080"

# Lists of supported operators and special functions used by the calculator.
special_operators = ["1/x","x²","√x","+/-"]
operators = ["/","x","-","+"]

# Stores the expression being built, while current_input holds the number currently being typed.
equation = []
current_input = ""


def sp_operate(x,o):
    # Apply a special operator to the current number.
    i = special_operators.index(o)
    result = 0
    if i == 0:
        result = 1 / x
    elif i == 1:
        result = x ** 2
    elif i == 2:
        try:
            result = x ** 0.5
        except ValueError:
            # If the square root is invalid, reset the display and show an error.
            clear_expression()
            display.configure(text="Invalid Input")
            return None
    elif i == 3:
        result = 0 - x

    # Make the output cleaner by removing a trailing .0 when possible.
    after_decimal = int(str(result).split(".")[1])
    if after_decimal != 0:
        return result
    else:
        return int(result)
    
def calculate(equation):
    # Build a string from the stored equation and evaluate it.
    text = "".join(equation)
    try:
        result = eval(text)
    except (ZeroDivisionError, SyntaxError, ValueError):
        # Handle invalid math operations such as division by zero.
        clear()
        display.configure(text="Impossible calculation")
        return None

    # Clear the stored equation after the result is calculated.
    equation.clear()

    # Make the output cleaner by removing a trailing .0 when possible..
    try:
        after_decimal = int(str(result).split(".")[1])
        if after_decimal != 0:
            return result
        else:
            return int(result)
    except IndexError:
        return int(result)
    


def disp(value):
    # This is the main button handler for the calculator.
    global current_input
    global equation

    if value.isdigit() or value == ".":
        # Build the current number as the user types it.
        current_input = current_input + value
    elif value in special_operators:
        # Apply a special function such as square root or reciprocal.
        if not current_input:
            display.configure(text="Impossible operation")
            return
        if current_input.count(".") > 1:
            clear_expression()
            display.configure(text="Invalid Input")
            return
        temp1 = sp_operate(float(current_input), value)
        if temp1 is None:
            return
        current_input = str(temp1)
    elif value in operators:
        # Store the current number and operator into the equation list.
        if current_input.count(".") > 1:
            clear_expression()
            display.configure(text="Invalid Input")
            return
        equation.append(current_input)
        current_input = ""
        if value != "x":
            equation.append(value)
        else:
            equation.append("*")
    elif value == "=":
        # Evaluate the full entered expression.
        if current_input.count(".") > 1:
            clear_expression()
            display.configure(text="Invalid Input")
            return

        if not equation and not current_input:
            display.configure(text="Impossible Operation")
            return
        equation.append(current_input)
        temp = calculate(equation)
        if temp is None:
            return
        current_input = str(temp)

    # Update the labels shown on screen.
    if equation:
        exp = " ".join(equation)
    else:
        exp = "".join(equation)
    expression.configure(text=exp)
    display.configure(text=current_input)

def clear():
    # Reset everything and clear the calculator display.
    global equation
    global current_input
    equation.clear()
    current_input = ""
    exp = "".join(equation)
    expression.configure(text=exp)
    display.configure(text=current_input)


def clear_expression():
    # Clear only the current input while keeping the stored equation visible.
    global current_input
    global equation
    current_input = ""
    if equation:
        exp = " ".join(equation)
    else:
        exp = "".join(equation)
    expression.configure(text=exp)
    display.configure(text=current_input)
    


        
        



    

# Display area at the top of the calculator.
D = tk.Frame(root,bg=grey)
D.grid(row=0, column=0, columnspan=4, sticky="nsew", pady=2)
expression = tk.Label(D, text="",bg=grey, fg=neon_cyan, font=("Arial", 10))
expression.grid(column=0, row=0, columnspan=4, sticky="nsew")
display = tk.Label(D, text="", bg=grey, fg=neon_cyan, font=("Arial", 16))
display.grid(column=0, row=1, columnspan=4, sticky="nsew")

# Build the calculator buttons.
border_buttons = ["1/x", "x²", "√x", "/", "x", "-", "+", "+/-", "0", ".", "="]
index = 0
for i in range(10, -3, -3):
    for j in range(4):
        value = str(i + j)
        # Replace the edge positions with the special buttons listed above.
        if (i == -2 or j == 3 or i == 10):
            value = border_buttons[index]
            index += 1

        number = tk.Button(
            root,
            text=f"{value}",
            font=("Arial", 16),
            bg=neon_pink,
            fg="white",
            command=lambda v=value: disp(v),
        )
        # The grid layout is arranged to resemble a calculator keypad.
        number.grid(row=abs(i - 10) // 3 + 1, column=j, sticky="nwse")

# Extra buttons for clearing the full calculation or just the current input.
tk.Button(root, text="C", font=("Arial", 16), bg=neon_pink, fg="white", command=clear).grid(
    row=6, column=0, columnspan=2, sticky="nwse"
)
tk.Button(root, text="CE", font=("Arial", 16), bg=neon_pink, fg="white", command=clear_expression).grid(
    row=6, column=2, columnspan=2, sticky="nwse"
)




root.mainloop()
