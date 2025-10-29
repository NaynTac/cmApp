from integral_functions import *
from tkinter import *


function = lambda x: sqrt(0.3*pow(x, 2) + 2.3) / (1.8 + sqrt(2*x + 1.6))
titles = [
"Метод левых прямоугольников (постоянный шаг)",
"Метод правых прямоугольников (постоянный шаг)",
"Метод трапеций",
"Метод парабол (метод Симпсона)",
"Метод левых прямоугольников (переменный шаг, способ 1)",
"Метод левых прямоугольников (переменный шаг, способ 2)"
]


def calculate_const(func):

	n = n_entry.get()

	try:
		n = int(n)
		if n not in range(1, 10_001): raise
		result["text"] = func(function, n)

	except:
		result["text"] = "Некорректный ввод"


def calculate_var(func):

	eps = eps_entry.get()

	try:
		eps = float(eps)
		if eps <= 0: raise
		result["text"] = func(function, eps)

	except:
		result["text"] = "Некорректный ввод"


def set_op(func, name):

	title["text"] = titles[name]

	if name < 4:
		result_button["command"] = lambda: calculate_const(func)

	else:
		result_button["command"] = lambda: calculate_var(func)


root = Tk()
root.title("Программный модуль \"Меню\"")
root.geometry("600x450")
root.resizable(False, False)
root.option_add("*tearOff", FALSE)

main_menu = Menu()
integral_menu = Menu()
const_step = Menu()
var_step = Menu()

equation = PhotoImage(file="img/equation.png")
equation_label = Label(image=equation)

title = Label(text=titles[0], font=20)
n_label = Label(text="Количество разбиений:")
eps_label = Label(text="Точность (Эпсилон):")
n_entry = Entry()
eps_entry = Entry()
result_label = Label(text="Результат:")
result = Label(text="-")
result_button = Button(text="Вычислить", command=lambda: calculate_const(left_rect))

title.pack(pady=40)
equation_label.pack()
n_label.pack(pady=10)
n_entry.pack()
eps_label.pack(pady=10)
eps_entry.pack()
result_label.pack(pady=15)
result.pack()
result_button.pack(pady=15)

main_menu.add_cascade(label="Вычисление интеграла", menu=integral_menu)

integral_menu.add_cascade(label="Постоянный шаг", menu=const_step)
integral_menu.add_cascade(label="Переменный шаг", menu=var_step)

const_step.add_command(label="Левые прямоугольники", command=lambda: set_op(left_rect, 0))
const_step.add_command(label="Правые прямоугольники", command=lambda: set_op(right_rect, 1))
const_step.add_command(label="Метод трапеций", command=lambda: set_op(trap_method, 2))
const_step.add_command(label="Метод парабол", command=lambda: set_op(parab_method, 3))

var_step.add_command(label="Левые прямоугольники (способ №1)", command=lambda: set_op(flr_var_method, 4))
var_step.add_command(label="Левые прямоугольники (способ №2)", command=lambda: set_op(slr_var_method, 5))

root.config(menu=main_menu)
root.mainloop()