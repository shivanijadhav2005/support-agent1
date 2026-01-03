from google import genai


class AIService:
    def __init__(self):
        self.client = genai.Client()

    def generate_reply(self, prompt):
        response = self.client.model.generate_reply(
            model1 = "gemini-2.5-flash", contents=prompt
        )
        return response.text
