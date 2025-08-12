# Import the Groq API client for LLM access
from groq import Groq

# Import API key and model name from config.py
from config.config import GROQ_API_KEY, MODEL_NAME


class LLM:
    def __init__(self):
        # Initialize the Groq API client with the provided API key from config.py
        self.client = Groq(api_key=GROQ_API_KEY)

    def generate(self, query, context):
        # Create a structured prompt that includes both the retrieved context and the user query
        prompt = f"Context:\n{context}\n\nQuestion:\n{query}\n\nAnswer:"

        # Send the request to the Groq API to create a chat completion
        completion = self.client.chat.completions.create(
            model=MODEL_NAME,  # The specific Groq LLM to use (from config.py)
            messages=[
                # System message sets the tone and role for the assistant
                {"role": "system", "content": "You are a helpful resort chef assistant."},
                # User message contains the combined context and original question
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,             # Lower temperature → more focused, less random answers
            max_completion_tokens=200    # Limit on how many tokens the model can generate in output
        )

        # Extract and return the model's generated text (first choice in response)
        return completion.choices[0].message.content.strip()
