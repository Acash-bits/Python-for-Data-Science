# Creating series of text fragment until the end of text

import spacy

txt = "List is arguably the most useful type in Python programming langugage."
nlp = spacy.load("en_core_web_sm")
doc = nlp(txt)

for w in doc:
    head_lefts = [t.text if t in t.head.lefts else 0 for t in doc[w.i:]]
    print(head_lefts)