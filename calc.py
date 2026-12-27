import tkinter as tk
import ast
import operator

# create the window. I SAID, CREATE THE DAMN WINDOW!
window = tk.Tk()
window.geometry("600x400")
window.title("simple-calculator")
calculator_frame = tk.Frame(window)
calculator_frame.place(relx=0.5, rely=0.5, anchor="center")

operators = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv
}

# evaluates an AST node (finally, you listened, Python! i'm impressed!)
def evaluate(node):
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            return node.value
        raise ValueError("Invalid number")

    elif isinstance(node, ast.BinOp):
        left = evaluate(node.left)
        right = evaluate(node.right)

        operation = operators.get(type(node.op))

        if operation is None:
            raise ValueError("Unsupported operator")

        return operation(left, right)

    else:
        raise ValueError("Unsupported expression")

# calculate the mathematical expression (yet again, Python managed to execute my working code!)
def calculate():
    expression = entry.get()

    try:
        tree = ast.parse(expression, mode="eval")
        result = evaluate(tree.body)

        entry.delete(0, tk.END)
        entry.insert(0, str(result))

    except (ValueError, SyntaxError, ZeroDivisionError):
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# hella lot of buttons
button1 = tk.Button(calculator_frame, text="1", command=lambda: button_clicked("1"))
button2 = tk.Button(calculator_frame, text="2", command=lambda: button_clicked("2"))
button3 = tk.Button(calculator_frame, text="3", command=lambda: button_clicked("3"))
button4 = tk.Button(calculator_frame, text="4", command=lambda: button_clicked("4"))
button5 = tk.Button(calculator_frame, text="5", command=lambda: button_clicked("5"))
button6 = tk.Button(calculator_frame, text="6", command=lambda: button_clicked("6"))
button7 = tk.Button(calculator_frame, text="7", command=lambda: button_clicked("7"))
button8 = tk.Button(calculator_frame, text="8", command=lambda: button_clicked("8"))
button9 = tk.Button(calculator_frame, text="9", command=lambda: button_clicked("9"))
button0 = tk.Button(calculator_frame, text="0", command=lambda: button_clicked("0"))
button_add = tk.Button(calculator_frame, text="+", command=lambda: button_clicked("+"))
button_subtract = tk.Button(calculator_frame, text="-", command=lambda: button_clicked("-"))
button_multiply = tk.Button(calculator_frame, text="*", command=lambda: button_clicked("*"))
button_divide = tk.Button(calculator_frame, text="/", command=lambda: button_clicked("/"))
button_equals = tk.Button(calculator_frame, text="=", command=calculate)

entry = tk.Entry(calculator_frame)
entry.grid(row=0, column=1, columnspan=3)

# if button clicked, insert that number or equasion sign inside the display
def button_clicked(number):
    entry.insert(tk.END, number)

# buttons again yay!
button1.grid(row=1, column=1)
button2.grid(row=1, column=2)
button3.grid(row=1, column=3)
button4.grid(row=2, column=1)
button5.grid(row=2, column=2)
button6.grid(row=2, column=3)
button7.grid(row=3, column=1)
button8.grid(row=3, column=2)
button9.grid(row=3, column=3)
button0.grid(row=4, column=2)
button_add.grid(row=5, column=1)
button_subtract.grid(row=5, column=2)
button_multiply.grid(row=5, column=3)
button_divide.grid(row=6, column=1)
button_equals.grid(row=6, column=2)

# creates the main loop that runs the window.
window.mainloop()

