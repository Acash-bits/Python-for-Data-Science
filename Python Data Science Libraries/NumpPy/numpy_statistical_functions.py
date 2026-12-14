# Using NumPy statistical functions
import numpy as np

# Salaries of employees
jeff_salary = [2700, 3000, 3000]
nick_salary = [2600, 2800, 2800]
tom_salary = [2300, 2500, 2500]

base_salary = np.array([jeff_salary, nick_salary, tom_salary])

# Bonuses of the employees
jeff_bonus = [500, 400, 400]
nick_bonus = [600, 300, 400]
tom_bonus = [200, 500, 400]

bonus = np.array([jeff_bonus, nick_bonus, tom_bonus])

salary_bonus = base_salary + bonus

# Printing highest salary recieved in 3 months
print("Highest salary received in 3 months:")
print(salary_bonus.max())

# Printing maximum salary paid to each employee
print("\nHighest salary paid to each employee within 3 months:")
print(np.amax(salary_bonus, axis = 1))

# Printing maximum salary paid to employee in last 3 months
print("\nHighest salary across 3 months:")
print(np.amax(salary_bonus, axis = 0))