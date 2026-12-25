import requests
import json

class CloneMindAgent:
    """
    Clone Mind: A lightweight local-first autonomous agent with
    bilingual support for English and Amharic (Ge'ez & Latin scripts).
    """

    def __init__(self, model: str = "qwen2.5-coder", base_url: str = "http://127.0.0.1:11434/v1"):
        self.model = model
        self.base_url = base_url
        self.system_prompt = (
            "You are Clone Mind, an open-source local AI assistant and coding agent. "
            "You natively understand and respond in English as well as Amharic "
            "(both Ge'ez script and Latin transliteration). Keep responses helpful, accurate, and concise."
        )

    def chat(self, user_message: str) -> str:
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": user_message}
            ],
            "temperature": 0.3
        }
        try:
            response = requests.post(f"{self.base_url}/chat/completions", json=payload, timeout=60)
            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"]
        except Exception as e:
            return f"Local backend error: {e}"

if __name__ == "__main__":
    agent = CloneMindAgent()
    print("Clone Mind Agent initialized (English & Amharic ready).")
    sample_prompt = "ሰላም! How can you help me build open-source software today?"
    print(f"User: {sample_prompt}")
    print(f"Agent: {agent.chat(sample_prompt)}")
