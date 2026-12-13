# Using a list as queue
from collections import deque

my_list = ['Pay Bills', 'Tidy Up', 'Walk The Dog', 'Go to the pharmacy',
            'Cook Dinner', 'Wash the Car']
queue = deque(my_list) # Converting list into deque object
queue.append('Wash the Car') # Addinng element to the right
print(queue.popleft(), '- Done!') # Removing the left most element
my_list_upd = list(queue) # Coverting deque back to list
print(my_list_upd) # Printing the updated list