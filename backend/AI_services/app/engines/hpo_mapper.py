import pandas as pd
import os
import re


class HPOMapper:

    def __init__(self):
        base = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        path = os.path.join(base, "datasets", "hpo_clean.csv")

        self.df = pd.read_csv(path)

        # Clean HPO names
        self.df["HPO_Name"] = self.df["HPO_Name"].astype(str).str.lower()

    # -------------------------
    # Negation Detection
    # -------------------------
    def is_negated(self, sentence, term):

        window = 5  # words before term
        tokens = sentence.split()

        for i, word in enumerate(tokens):

            if term in word:

                start = max(i - window, 0)
                context = " ".join(tokens[start:i])

                if any(
                    neg in context
                    for neg in ["no", "not", "without", "absence"]
                ):
                    return True

        return False

    # -------------------------
    # Main HPO Mapping
    # -------------------------
    def map_text(self, text):

        text_lower = text.lower()

        detected = set()

        for term in self.df["HPO_Name"]:

            if len(term) < 4:
                continue

            if term in text_lower:
                detected.add(term)

        return list(detected)
