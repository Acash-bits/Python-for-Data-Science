# Combining three series into a single data frame

import pandas as pd

emps_name = ['Jeff Russell', 'Jane Boorman', 'Tom Heints']
emps_emails = ['jeff.russell', 'jane.boorman', 'tom.heints']
emps_phones = ['+011 1234567', '+91 7048930', '1800 0210 324']
emps_code = [9001, 9002, 9003]

# Creating series of the above given data
names = pd.Series(emps_name, index=emps_code, name = 'Emp Name')
emails = pd.Series(emps_emails, index=emps_code, name = 'Emp Emails')
phone_number = pd.Series(emps_phones, index=emps_code, name = 'Emp Phone Number')

# Creating data frame from the above series
df = pd.concat([names,emails,phone_number], axis = 1)
df.index.name = 'Emp Code'
print(df)