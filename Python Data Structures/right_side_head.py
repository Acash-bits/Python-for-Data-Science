# Printing words whose "heads" are to their right

import spacy

txt = "List is arguably the most useful type in Python programming langugage."
nlp = spacy.load("en_core_web_sm")
doc = nlp(txt)
head_lefts = [t.text if t in t.head.lefts else 0 for t in doc]
print(head_lefts)