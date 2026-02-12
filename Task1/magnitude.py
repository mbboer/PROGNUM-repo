#!/usr/bin/env python
# coding: utf-8

# Magnitude calculations

# In[6]:


# Sirius data
apparentMagnitude = -1.46
absoluteMagnitude = 1.45

# The distance is related to the magnitudes as m-M=5.Log(d/10)
# 1 Parsec = 3.26164 ly

m1 = apparentMagnitude
M1 = absoluteMagnitude

print("Given Sirius data:")
print("m = apparentMagnitude = -1.46")
print("M = absoluteMagnitude = 1.45")


m = float(input("apparent="))
M = float(input("absolute="))

print(f"distance {10.0 * pow( 10.0, (m-M)/5.0 ) * 3.26164} lightyears")


# In[ ]:




