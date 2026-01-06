import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_NINJAS_KEY")
print("Clé api:", API_KEY)

def get_brainteaser():
    url = "https://api.api-ninjas.com/v1/riddles"
    headers = {
        "X-Api-Key": API_KEY
    }

    response = requests.get(url, headers=headers, timeout=10)

    if response.status_code != 200:
        return "❌ Impossible de récupérer une énigme aujourd’hui."

    data = response.json()[0]

    question = data["question"]
    answer = data["answer"]

    message = (
        "🧠 **Brainteaser du jour**\n\n"
        f"❓ {question}\n\n"
        f"💡 **Réponse :** ||{answer}||"
    )

    return message
