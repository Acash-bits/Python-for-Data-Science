# Using different NumPy statistical functions

import numpy as np

# Salaries of employees
jeff_salary = [2700, 3000, 3000]
nick_salary = [2600, 2800, 2800]
tom_salary = [2300, 2500, 2500]

# Converting the salaries data into arrays
base_salary = np.array([jeff_salary, nick_salary, tom_salary])

# Bonuses of the employees
jeff_bonus = [500, 400, 400]
nick_bonus = [600, 300, 400]
tom_bonus = [200, 500, 400]

# Converting bonuses data into arrays
bonus = np.array([jeff_bonus, nick_bonus, tom_bonus])

# Adding salary with bonus received
salary_bonus = base_salary + bonus

# Highest salary paid to each employee within 3 months
emp_hightest_salary = np.amax(salary_bonus , axis =1)

# Highetst salary among the top salary received to employees
highest_salary = np.amax(emp_hightest_salary, axis = 0)
print(f"Highest salary among the employees is: {highest_salary}")

# Finding the median of highest salaries
mean_salary = np.mean(emp_hightest_salary)
print(f"\nMean salary among employees is: {mean_salary}")

# Finding the average salary between the employees
average_salary = np.average(salary_bonus)
print(f'\nAverage salary of employees is: {average_salary}')