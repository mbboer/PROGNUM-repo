#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# Import necessary functions
from math import sqrt

# User input for variables
a = float(input("Enter a value for a: "))
b = float(input("Enter a value for b: "))
c = float(input("Enter a value for c: "))

# Calculation for the Discriminant
D = (b ** 2) - 4 * a * c

# Print amount of solutions and possible answers
if D > 0 :
    print(f"x_1 = {(-b + sqrt(D)) / (2 * a)}")
    print(f"x_2 = {(-b - sqrt(D)) / (2 * a)}")
elif D == 0 :
    print(f"x = {(-b) / (2 * a)}")
else :
    print("f(x) has no solution")

