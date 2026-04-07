from ollama import chat, ChatResponse

class LLM():
    def __init__(self, model_id: str):
        self.model_id = model_id
        self.messages = [{"role": "system", "content": "You are a helpful assistant."}]

    def chat(self, message: str):
        self.messages.append({"role": "user", "content": message})

        response: ChatResponse = chat(
            model=self.model_id,
            messages=self.messages
        )

        reply = response.message.content
        self.messages.append({"role": "assistant", "content": reply})
        return reply

if __name__ == "__main__":
    llm = LLM("gemma4:e4b")
    llm.chat('whats up')
