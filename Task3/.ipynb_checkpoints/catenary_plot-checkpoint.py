#!/usr/bin/env python
# coding: utf-8

# In[1]:


# Import necessary data
from matplotlib import pyplot as plt
from math import cosh
import numpy as np

# Plotting the function
x = list(range(-5, 6))     
y_values = []
for i in x:
    y = cosh(i)
    y_values.append(y)
plt.plot(x, y_values, label="cosh(x)")

x_np = np.arange(-5, 6, 1)
y_values_np = np.cosh(x_np)
plt.plot(x_np, y_values_np, label="cosh(x)_np")

# Decorating plot
plt.title("Catenary", fontsize = 14)
plt.grid()
plt.xlabel("x", fontsize = 12)
plt.ylabel("cosh(x)", fontsize = 12)
plt.xticks(range(-5, 6, 1))
plt.yticks(range(0, 80, 10))
plt.legend()
plt.show()


# In[ ]:




