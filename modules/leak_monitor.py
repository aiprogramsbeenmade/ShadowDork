import os
import requests
from dotenv import load_dotenv
from core.base_module import BaseModule

# Carica le variabili dal file .env
load_dotenv()


class LeakMonitor(BaseModule):
    def __init__(self):
        self.api_url = "https://leak-lookup.com/api/search"
        # Legge la chiave dal sistema (file .env)
        self.api_key = os.getenv("LEAK_LOOKUP_KEY")

    def run(self, email=None):
        if not self.api_key:
            return "Errore: API Key non trovata nel file .env"

        if not email:
            return "Errore: Inserire un indirizzo email."

        payload = {
            'key': self.api_key,
            'type': 'email',
            'query': email
        }

        try:
            response = requests.post(self.api_url, data=payload, timeout=10)
            data = response.json()

            if data.get("error") == "false":
                leaks = data.get("message", [])
                return leaks if leaks else "Nessun leak trovato."
            else:
                return f"Errore API: {data.get('message')}"
        except Exception as e:
            return f"Errore di rete: {str(e)}"