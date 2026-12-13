import spacy

txt = "List is a ubiquitous data structure in the Python Programming language"
nlp = spacy.load('en_core_web_sm')
doc = nlp(txt)
for t in doc:
    print(f"The word's ({t.text}) head is ({t.head.text})") # Word and it's head