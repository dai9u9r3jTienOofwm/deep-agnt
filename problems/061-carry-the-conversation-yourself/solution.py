class Chat:
    """A conversation with a model."""

    def __init__(self, llm, system):
        self.llm = llm
        self.system = system
        self.messages = []

    def send(self, text):
        """Send the user's message. Return the model's reply."""
        self.messages.append({"role": "user", "content": text})

        try:
            response = self.llm.messages.create(
                system = self.system, 
                messages = self.messages,
                max_tokens=300,
            )
            self.messages.append({"role": "assistant", "content": response.text})
            return response.text
        except Exception:
            self.messages = self.messages[:-1]
            raise
        
