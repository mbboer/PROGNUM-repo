#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# Import necessary functions
import numpy as np

# User input R, P, S
print("For this game of rock paper scissors, you as user can input your pick first.")
print("After you input your choice, the computer will randomly generate it's choice.")
print("This is followed by the result of who won or if it was a tie.")
print("If you want rock, put in R. For paper, put in P and for scissors put in S.")
Input = input("Enter your input here: ")

# Getting the programme to generate R, P, S
Output = np.random.choice(['R', 'P', 'S'])
print("computers output: ", Output)

# Judging the result
if Input == Output:
    print("It's a tie")
elif Input != Output:
    if Input == 'R' and Output == 'S':
        print("You won! :)")
    elif Input == 'P' and Output == 'R':
        print("You won! :)")
    elif Input == 'S' and Output == 'P':
        print("You won! :)")
    else:
        print("You lost :(")

