# Counting the number of occurences of each word in a text phrase

txt = '''Python is one of the most promising programming languages today. Due 
to the simplicity of Python syntax, many researchers aannd scientists prefer
python over many other languages'''

# Removing the punctuation from the text
txt = txt.replace('.', '').replace(",", "")

# Spliting the text into words
lst = txt.split()

# Counting the occurences of each word in a list
dct = {}
for w in lst:
    c = dct.setdefault(w,0)
    dct[w] += 1

dct_sorted = dict(sorted(dct.items(), key = lambda x : x[1], reverse=True))
print(dct_sorted)