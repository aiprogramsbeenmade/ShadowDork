import urllib.parse
from core.base_module import BaseModule


class DorkEngine(BaseModule):
    def __init__(self):
        # Dork per domini/siti web
        self.domain_queries = {
            "Documenti Sensibili": 'site:{target} filetype:pdf "confidenziale"',
            "File Config": 'site:{target} filetype:env OR filetype:log',
        }
        # Dork per persone (Identity OSINT)
        self.identity_queries = {
            "Social & Profili": '"{target}" site:linkedin.com OR site:facebook.com OR site:instagram.com',
            "Documenti Pubblici": '"{target}" filetype:pdf OR filetype:doc',
            "Menzioni News/Blog": '"{target}" -site:facebook.com -site:linkedin.com',
            "Pastebin & Leaks": 'site:pastebin.com "{target}"'
        }

    def run(self, target=None):
        if not target: return "Target mancante."

        # Logica: se c'è un punto nel target, lo trattiamo come dominio, altrimenti come persona
        queries_to_use = self.domain_queries if "." in target else self.identity_queries

        links = {}
        for name, query in queries_to_use.items():
            formatted = query.format(target=target)
            encoded = urllib.parse.quote(formatted)
            links[name] = f"https://www.google.com/search?q={encoded}"
        return links