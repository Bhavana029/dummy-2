from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


class NLPPhenotypeEngine:

    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def extract_from_checklist(self, text, checklist_terms, threshold=0.65):

        if not checklist_terms:
            return []

        text = text.lower()
        sentences = text.split(".")

        sentence_embeddings = self.model.encode(sentences)
        term_embeddings = self.model.encode(checklist_terms)

        detected = []

        for sent_emb in sentence_embeddings:

            similarities = cosine_similarity(
                [sent_emb],
                term_embeddings
            )[0]

            best_index = np.argmax(similarities)
            best_score = similarities[best_index]

            if best_score >= threshold:
                detected.append(checklist_terms[best_index])

        return list(set(detected))
