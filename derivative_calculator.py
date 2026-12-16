import tkinter as tk
from tkinter import messagebox
import numpy as np
import matplotlib.pyplot as plt
import sympy as sp
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

#functions 사용자가 입력한 수학식을 받아옴
def make_function(expr_str):
    x = sp.symbols('x')
    try:
        expr = sp.sympify(expr_str)
        f = sp.lambdify(x, expr, modules=["numpy"])
        return f, expr
    except:
        raise ValueError("error!")
    
#사용자가 입력한 함수와 범위를 가져온다.
def calculate_values():
    expr_str = entry.get()
    xmin = float(xmin_entry.get())
    xmax = float(xmax_entry.get())
    x_vals = np.linspace(xmin, xmax, 400)

    f, expr = make_function(expr_str)
    y_vals = f(x_vals)

    derivative = sp.diff(expr, sp.symbols('x'))
    f_prime = sp.lambdify(sp.symbols('x'), derivative, modules=["numpy"])
    y_prime = np.vectorize(f_prime)(x_vals)

    return x_vals, y_vals, y_prime

# 함수 calculate_values() 를 호출해서 계산 결과를 가져온다.
def plot():
    try:
        x_vals, y_vals, y_prime = calculate_values()

        ax.cla()
        ax.plot(x_vals, y_vals, label="f(x)")
        ax.plot(x_vals, y_prime, label="f'(x)")
        ax.set_title("f(x) and f'(x)")
        ax.grid(True)
        ax.legend()
        canvas.draw()

    except Exception as e:
        messagebox.showerror("Error", str(e))


def clear_plot():
    ax.cla()
    ax.set_title("f(x) and f'(x)")
    ax.grid(True)
    canvas.draw()

#프로그램 창 생성.
def main():
    global root, entry, xmin_entry, xmax_entry, ax, canvas

    #GUI
    root = tk.Tk()
    root.title("Derivative Graphing Calculator")

    #input
    tk.Label(root, text="f(x) =").grid(row=0, column=0)
    entry = tk.Entry(root, width=30)
    entry.grid(row=0, column=1, columnspan=3)
    #example
    entry.insert(0, "x**2")

    # x range
    tk.Label(root, text="X min:").grid(row=1, column=0)
    xmin_entry = tk.Entry(root, width=10)
    xmin_entry.grid(row=1, column=1)
    #example
    xmin_entry.insert(0, "-10")

    tk.Label(root, text="X max:").grid(row=1, column=2)
    xmax_entry = tk.Entry(root, width=10)
    xmax_entry.grid(row=1, column=3)
    #example
    xmax_entry.insert(0, "10")

    # Figure
    fig, ax = plt.subplots(figsize=(6, 4))
    canvas = FigureCanvasTkAgg(fig, master=root)
    canvas.get_tk_widget().grid(row=3, column=0, columnspan=5)

    # buttons
    plot_button = tk.Button(root, text="Plot", command=plot)
    plot_button.grid(row=0, column=4, padx=5)

    clear_button = tk.Button(root, text="Clear", command=clear_plot)
    clear_button.grid(row=1, column=4, padx=5)

    root.mainloop()

if __name__ == "__main__":
    main()
