# Removing the duplicates from sequence using sets

lst = ['John Silver', 'Tim Jemison', 'John Silver', 'Maya Smith']
lst = list(set(lst))
print(lst)

# Using sorted function to preserve the order in which it was created
lst=list(sorted(set(lst), key=lst.index))
print("\n The list with order preserved")
print(lst)