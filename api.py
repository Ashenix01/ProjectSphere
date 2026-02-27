import spacy
nlp=spacy.load('en_core_web_md')

def nerAPI(text):
    doc=nlp(text)
    nertext=""
    for ent in doc.ents:
        nertext+=f"{ent.text} ({ent.label_} >>> {spacy.explain(ent.label_)})\n"
    return nertext