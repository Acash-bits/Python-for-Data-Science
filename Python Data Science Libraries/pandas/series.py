# Creating series from a python list

import pandas as pd

data = ['Jeff Russell', 'Jane Boorman', 'Tom Heints']
emps_name = pd.Series(data)

print(emps_name)