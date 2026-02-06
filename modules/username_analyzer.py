import requests
from core.base_module import BaseModule


class UsernameAnalyzer(BaseModule):
    def __init__(self):
        # Definiamo il sito e la stringa che indica che l'utente NON esiste
        self.platforms = {
            "GitHub": {"url": "https://github.com/{}", "err": "Not Found"},
            "Reddit": {"url": "https://www.reddit.com/user/{}/", "err": "User not found"},
            "Steam": {"url": "https://steamcommunity.com/id/{}", "err": "The specified profile could not be found"},
            "Instagram": {"url": "https://www.instagram.com/{}/", "err": "Login • Instagram"},
            "Pinterest": {"url": "https://www.pinterest.com/{}/", "err": "User not found"}
        }

    def run(self, username=None):
        if not username:
            return "Errore: Inserire uno username."

        found_accounts = []
        # User-Agent più realistico per evitare blocchi
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"
        }

        for name, info in self.platforms.items():
            target_url = info["url"].format(username)
            try:
                # Usiamo GET invece di HEAD per leggere il contenuto della pagina
                response = requests.get(target_url, headers=headers, timeout=5, allow_redirects=True)

                # Verifichiamo:
                # 1. Che lo status sia 200
                # 2. Che la stringa di errore NON sia presente nel testo della pagina
                if response.status_code == 200 and info["err"].lower() not in response.text.lower():
                    found_accounts.append({"platform": name, "url": target_url})
            except Exception as e:
                continue

        return found_accounts