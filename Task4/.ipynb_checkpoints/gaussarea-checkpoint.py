#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# Import necessary functions
import numpy as np
from matplotlib import pyplot as plt
from scipy import integrate

# Creating user input
A = float(input("Enter a value for A: "))
x0 = float(input("Enter a value for x0: "))
sigma = float(input("Enter a value for sigma: "))
z0 = float(input("Enter a value for z0: "))
a = float(input("Enter the lower bound: "))
b = float(input("Enter the upper bound: "))

# Defining function
def gauss(x, A, x0, sigma, z0):
   return A*np.exp(-(x-x0)**2/(2*sigma**2))+z0

# Finding the area

area = integrate.quad(gauss, a, b, args=(A, x0, sigma, z0))[0]


# Plotting function
x_min = min(a, x0 - 5 * sigma)
x_max = max(b, x0 + 5 * sigma)
x = np.linspace(x_min, x_max, 400)
plt.plot(x, gauss(x, A, x0, sigma, z0), label='Gaussian distribution')
plt.fill_between(x, gauss(x, A, x0, sigma, z0), 0, where=(x >= a) & (x <= b), alpha = 0.5, label=f"Area = {area:.2f}")
plt.ylim(0, None)
plt.legend()
plt.show()

