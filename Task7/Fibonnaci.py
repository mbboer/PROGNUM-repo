#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np


class Fibonacci:
    """Class for calculating Fibonacci sequence"""
    def __init__(self, n1, n2, N, M, **args):
        self.fibo = [n1, n2]
        self.result = []
        
        self.N = N
        self.M = M
        
    def Nth_number(self):
        for i in range(2, self.N):
            self.fibo.append(self.fibo[-1] + self.fibo[-2])
        return self.fibo
        
    def divisible_M(self):
        if len(self.fibo) < self.N:
            self.Nth_number()
        for j in self.fibo:
            if j % self.M == 0:
                self.result.append(j)
        return self.result

fibonacci = Fibonacci(0, 1, 100, 7)
print(fibonacci.divisible_M())


# In[ ]:




