import pandas as pd
import os

class ClinVarEngine:

    def __init__(self):
        base = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        path = os.path.join(base, "datasets", "clinvar_filtered.csv")
        self.df = pd.read_csv(path)

    def validate(self, gene, variant):
        result = self.df[
            (self.df["Gene"] == gene) &
            (self.df["Variant"] == variant)
        ]
        if result.empty:
            return "Not Found"
        return result.iloc[0]["ClinicalSignificance"]
