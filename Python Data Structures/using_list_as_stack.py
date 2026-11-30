# Using list as a stack
# Last in First Out (LIFO Methdology)

my_list = ['Pay Bills', 'Tidy Up', 'Walk The Dog', 'Go to the pharmacy',
            'Cook Dinner', 'Wash the Car']
stack = []
for task in my_list:
    stack.append(task)

while stack:
    print(stack.pop(), "- Completed!")
print("\nThe stack is empty")