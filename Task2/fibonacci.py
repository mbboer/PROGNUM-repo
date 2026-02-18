#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# Starting values Fibonacci sequence
v_1 = 1    #First starting value
v_2 = 2    #Second starting value

# Calculating new terms

for i in range(99):      #range goes to 99, because python's counting starts at 0
    v_3 = v_1 + v_2      
    v_1 = v_2            
    v_2 = v_3
print(f"100-th term= {v_1}")

