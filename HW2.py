# HW2
# CS 303E
# Name: Nathan Chen
# EID: nc28494
# This homework assignment tests how to import libraries, store and use 
# f-strings, specifically how to use format specifiers in outputs. 
# The program calculates the radius of a pentagon, formats a pay stub, 
# and plays rock, paper, scissors.

import random as rd
import math as m

# Calculates and prints the area of a pentagon given radius
pent_radius = eval(input("Enter the radius of the pentagon: "))
pent_side = 2 * pent_radius * m.sin(m.pi / 5)
pent_area = 5 / (4 * m.sqrt(5 - 2 * m.sqrt(5))) * pent_side ** 2
print(f"The area of the pentagon is {pent_area:.2f} units squared.")

print()

# Calculates and prints employee gross pay, deductions, and net pay
emp_name = input("Enter employee's name: ")
hrs_worked = eval(input("Enter number of hours worked this week: "))
hr_rate = eval(input("Enter hourly pay rate: "))
fed_tax = int(input("Enter federal tax withholding rate (%): "))
state_tax = float(input("Enter state tax withholding rate (%): "))
print()
# Secondary calculations derived from user input
gross_pay = hrs_worked * hr_rate
fed_with = gross_pay * (fed_tax / 100)
state_with = gross_pay * (state_tax / 100)
net_pay = gross_pay - fed_with - state_with
# Convert variables to f-strings for formatting
dlr_hr_rate = f"${hr_rate:.2f}" # dlr adds dollar/$ sign
dlr_gross_pay = f"${gross_pay:.2f}"
dlr_fed_with = f"${fed_with:.2f}"
dlr_state_with = f"${state_with:.2f}"
# Print out formatted employee pay stub
print("Weekly Pay Statement for", emp_name)
print(f"Hours Worked: {hrs_worked:8.1f}")
print(f"Pay Rate: {dlr_hr_rate:>12}")
print(f"Gross Pay: {dlr_gross_pay:>11}")
print("Deductions:")
print(f"  Federal Withholding ({fed_tax}%): {dlr_fed_with:>7}")
print(f"  State Withholding ({state_tax}%): {dlr_state_with:>8}")
print(f"Net Pay: ${net_pay:.2f}")

print()

# Play rock, paper, scissors with the computer
user_choice = input("Choose rock, paper, or scissors: ")
comp_num = rd.randint(0, 2)  # 0 means rock, 1 means paper, 2 means scissors
if comp_num == 0:
    print(f"Computer is rock. You are {user_choice}.")
elif comp_num == 1:
    print(f"Computer is paper. You are {user_choice}.")
else:
    print(f"Computer is scissors. You are {user_choice}.")
    
if user_choice == "rock":
    if comp_num == 0:
        print("Draw.")
    elif comp_num == 1:
        print("Computer wins.")
    else:
        print("You win.")

if user_choice == "paper":
    if comp_num == 0:
        print("You win.")
    elif comp_num == 1:
        print("Draw.")
    else:
        print("Computer wins.")

if user_choice == "scissors":
    if comp_num == 0:
        print("Computer wins.")
    elif comp_num == 1:
        print("You win.")
    else:
        print("Draw.")
