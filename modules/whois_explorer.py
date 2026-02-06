import whois
from core.base_module import BaseModule


class WhoisExplorer(BaseModule):
    def run(self, domain=None):
        if not domain or "." not in domain:
            return "Errore: Inserire un dominio valido (es. google.com)."

        try:
            w = whois.whois(domain)
            # Estraiamo solo le info vitali per il report
            info = {
                "Registrar": w.registrar,
                "Creation Date": str(w.creation_date),
                "Expiration Date": str(w.expiration_date),
                "Name Servers": w.name_servers,
                "Emails": w.emails
            }
            return info
        except Exception as e:
            return f"Errore WHOIS: {str(e)}"