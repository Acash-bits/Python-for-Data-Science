# Combining multiple series in Data Frame

import pandas as pd

emps_name = ['Jeff Russell', 'Jane Boorman', 'Tom Heints']
emps_emails = ['jeff.russell', 'jane.boorman', 'tom.heints']
emps_code = [9001, 9002, 9003]

# Converting data into series
emps_data = pd.Series(emps_name, index=emps_code)
emails_data = pd.Series(emps_emails, index=emps_code, name = 'Emails') # series name = Emails

# Naming the series of employee name
emps_data.name = 'Emp Name'

#  Concatinating with 'emps_email' Series
df = pd.concat([emps_data, emails_data], axis=1)

# Naming the index header as
df.index.name = 'Emp Code'

print(df)