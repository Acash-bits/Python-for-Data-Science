# Converting JSON document to a panda object
import json
import pandas as pd
from io import StringIO

data = [
    {"Empno": 9001, "Salary": 3000},
    {"Empno": 9002, "Salary": 2800},
    {"Empno": 9003, "Salary": 2500}
]

json_data = json.dumps(data)

# Wrap the JSON string in StringIO when reading it
salary = pd.read_json(StringIO(json_data))
salary = salary.set_index("Empno")

print(salary)