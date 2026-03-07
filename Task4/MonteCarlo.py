#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# Import necessary functions
import numpy as np
from numpy import *

# Code for user input
f = input("Enter a function f(x)= ")
a = eval(input("Enter lower bound a = "))
b = eval(input("Enter upper bound b = "))
c = int(input("Enter amount of points you want to evaluate c = "))
x = np.random.uniform(a, b, c)

# Calculating the integral
def func(x):
    return eval(f)

integral = ((b - a) / c) * np.sum(func(x))
print(f"Monte Carlo integration for your given function: {integral}")

