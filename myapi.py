
import spacy
from textblob import TextBlob
from transformers import pipeline
import os

class API:

    def __init__(self):
        self.nlp = spacy.load("en_core_web_sm")
        self.emotion_model = pipeline(
            "text-classification",
            model="j-hartmann/emotion-english-distilroberta-base",
            token=os.getenv("HF_TOKEN"),
            return_all_scores=True
        )

    def sentiment(self, text):
        blob = TextBlob(text)
        return blob.sentiment
        return result.polarity, result.subjectivity


    def ner(self, text):
        doc = self.nlp(text)
        return [(ent.text, ent.label_) for ent in doc.ents]

    def emotion_prediction(self, text):
        result = self.emotion_model(text)

        print("RAW RESULT:", result)

        # Case 1: nested list (most common)
        if isinstance(result, list) and len(result) > 0:
            if isinstance(result[0], list):
                result = result[0]

            # Now ensure items are dicts
            if isinstance(result[0], dict):
                return {item['label']: item['score'] for item in result}

        # Case 2: single dict
        if isinstance(result, dict):
            return {result.get('label'): result.get('score')}

        # Case 3: string or unexpected
        return {"error": f"Unexpected output: {result}"}