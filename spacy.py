# Spacy

import spacy

nlp = exercise_spacy.load("en_core_web_sm")
doc = nlp("The students wrote three programs and read two books.")

for token in doc:
    print(token.lemma_)
# ['student', 'program', 'book']
