#!/usr/bin/env python
# coding: utf-8

# In[1]:


# List of masses
masses = [1.9891e+30, 1.8986e+27, 
          5.6846e+26, 1.0243e+26, 8.6810e+25,
          5.9736e+24, 4.8685e+24, 6.4185e+23, 
          3.3022e+23, 7.349e+22, 1.25e22]

# Print new list
new_masses = []
for i in masses:
    if i > masses[-2]:
        new_masses.append(i)
print(f"new list: {new_masses}")

# Slice of list
indices = slice(-5, None, 1)
slice_masses = masses[indices]
print(f"slice_masses = {slice_masses}")

# Average mass in new list
print(f"Average_mass = {sum(slice_masses) / len(slice_masses)}")


# In[ ]:




