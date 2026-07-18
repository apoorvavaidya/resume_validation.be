from rapidfuzz import process, fuzz
from nltk.tokenize import word_tokenize
import re

def preprocess(text:str)->str:
    text=text.lower()
    text=re.sub(r"\s+","",text)

    tokens=word_tokenize(text)
    return " ".join(tokens)

def fuzzy_match(query, choices, threshold=80):
    processed_choices = {
        preprocess(choice): choice
        for choice in choices
    }
    result = process.extractOne(
        preprocess(query),
        processed_choices.keys(),
        scorer=fuzz.token_sort_ratio
    )

    if result is None:
        return None

    match, score, _ = result  
    if score >= threshold:
        return processed_choices[match]

    return None  