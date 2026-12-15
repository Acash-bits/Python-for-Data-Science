# Creating series with user defined indices

import pandas as pd

data = ['Jeff Russell', 'Jane Boorman', 'Tom Heints']
emp_names = pd.Series(data, index = [9001, 9002, 9003])

print(emp_names)