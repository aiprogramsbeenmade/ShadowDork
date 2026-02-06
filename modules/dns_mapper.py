import dns.resolver
from core.base_module import BaseModule


class DNSMapper(BaseModule):
    def __init__(self):
        # Lista di sottodomini comuni da testare
        self.subdomains = ['www', 'dev', 'test', 'admin', 'mail', 'api', 'stage', 'vpn', 'backend']

    def run(self, domain=None):
        if not domain: return "Dominio mancante."

        found_subs = []
        for sub in self.subdomains:
            target = f"{sub}.{domain}"
            try:
                # Cerchiamo record di tipo 'A' (indirizzi IP)
                answers = dns.resolver.resolve(target, 'A')
                ips = [str(ip) for ip in answers]
                found_subs.append({"subdomain": target, "ips": ips})
            except (dns.resolver.NXDOMAIN, dns.resolver.NoAnswer):
                continue
            except Exception:
                continue
        return found_subs