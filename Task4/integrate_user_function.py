#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# Have user input their own function and evaluate with info about errors
# ----------------------------------------------------------------------

# Import necessary functions
from numpy import sin, cos, exp, pi
import numpy as np
from scipy import integrate

# Code for user input
# ---------------------

# Inserting function
# ------------------
while True:
    func = input("Enter a function f(x)= ")

    try:
        x = 1               # Set a temporary value for x
        test = eval(func)
        del x

        if callable(test):        # Tests if the function can be called like a function
            raise TypeError

        f = lambda x: eval(func)
        break

    except NameError:
        print("Error: Invalid input. Your function can only be comprised of sin, cos and exp. Multiplication can be indicated using '*', division using '/' and taking a power using '**'")

    except TypeError:
        print("Error: Invalid input. Your function has to depend on x (for example: sin(x) or exp(x)")

    except SyntaxError:
        print("Error: Invalid expression. Something in your function is incomprehensible for python")

# Inserting bounds
# ----------------
while True:
    try:
        a = eval(input("Enter lower bound for integral: a = "))
        b = eval(input("Enter upper bound for integral: b = "))
        break

    except NameError:
        print("Error: Invalid input. Your bounds must be numbers or an expression like pi")

    except SyntaxError:
        print("Error: Invalid expression. Something in your bounds is incomprehensible for python")

# Calculating given integral
# ------------------------------
while True:
    try:
        integral = integrate.quad(f, a, b)[0]
        print(f"Integral of {func} from {a} to {b} calculated using scipy = {integral}")
        break

    except ZeroDivisionError:
        print("Error: Impossible integral. Division by zero during integration")

    except ValueError:
        print("Error: Impossible integral. Invalid value during integration.")

