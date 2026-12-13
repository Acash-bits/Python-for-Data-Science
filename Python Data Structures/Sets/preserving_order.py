# Using set to remove duplicates and preserve the order

lst = ['John Silver', 'Tim Jemison', 'John Silver', 'Maya Smith']
lst = list(sorted(set(lst), key=lst.index))
print("\n The list with order preserved")
print(lst)