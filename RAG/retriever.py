from sklearn.feature_extraction.text import TfidfVectorizer   # Import tool to convert text into TF‑IDF numeric vectors
from sklearn.metrics.pairwise import cosine_similarity        # Import function to compute similarity between vectors

class Retriever:
    def __init__(self, documents):
        self.documents = documents                            # Save the input list of document dicts as an instance variable: self.documents
        self.vectorizer = TfidfVectorizer()                    # Create a TF‑IDF vectorizer and store it as self.vectorizer
        self.doc_texts = [doc["text"] for doc in documents]    # Extract the "text" field from each doc and store in self.doc_texts
        self.doc_embeddings = self.vectorizer.fit_transform(   # Fit the TF‑IDF model on all doc texts and
            self.doc_texts                                     # transform them into a document-term matrix -> self.doc_embeddings
        )

    def retrieve(self, query, k=3):
        query_vec = self.vectorizer.transform([query])         # Convert the query text into a TF‑IDF vector using same vocab as self.vectorizer
        similarities = cosine_similarity(                      # Compute cosine similarity between query and all doc vectors
            query_vec, self.doc_embeddings
        ).flatten()                                             # Flatten result into 1D array of similarity scores
        top_indices = similarities.argsort()[-k:][::-1]         # Get indices of top k scores: argsort -> take last k -> reverse for high→low
        return "\n".join(                                       # Join together the top matching document texts into one string
            [self.documents[i]["text"] for i in top_indices]    # Lookup each top matching doc by its index from self.documents
        )
