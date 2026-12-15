# Accessing an element in the series

import pandas as pd

emp_name = ['Jeff Russell','Jane Boorman', 'Tom Heints']
emp_code = [9001, 9002, 9003]

emps_data = pd.Series(emp_name, index = emp_code)

# Accessing emp with code 9001
print(emps_data[9002])

# Using loc property to get the element
print(emps_data.loc[9001])

# Using iloc property to get the element
print(emps_data.iloc[1])

# Accessing multiple elements using slice operations
print(emps_data.loc[9002:9003])

# Using slicing to define the range of elements
print(emps_data.iloc[0:2])