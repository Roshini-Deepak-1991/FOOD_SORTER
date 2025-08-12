# Import the Retriever class from the local retriever.py file
from .retriever import Retriever

# Import the LLM (Large Language Model) class from the local llm.py file
from .llm import LLM

from dotenv import load_dotenv

load_dotenv()

class RAGPipeline:
    def __init__(self, documents):
        # Create a Retriever instance that will be used to fetch relevant context based on the query
        self.retriever = Retriever(documents)
        # Create an LLM instance that will be used to generate a final answer based on the query and retrieved context
        self.llm = LLM()

    def ask(self, query):
        # Step 1: Retrieve relevant context from the provided documents based on the input query
        context = self.retriever.retrieve(query)
        # Step 2: Pass the user query and the retrieved context to the LLM and return its generated answer
        return self.llm.generate(query, context)
