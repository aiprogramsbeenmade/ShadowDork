from rich.console import Console
from rich.panel import Panel
from modules.metadata_mapper import MetadataMapper
from modules.leak_monitor import LeakMonitor
from modules.dork_engine import DorkEngine
from utils.helpers import generate_html_report, generate_full_report
from modules.username_analyzer import UsernameAnalyzer
from modules.whois_explorer import WhoisExplorer
from modules.dns_mapper import DNSMapper

console = Console()


def main():
    console.print(Panel.fit("SHADOWDORK v1.0 - OSINT Framework", style="bold red"))

    while True:
        console.print("\n[1] Analisi Metadati Immagini (GPS)")
        console.print("[2] Verifica Leak Email")
        console.print("[3] Google Dorking")
        console.print("[4] Username Scan")
        console.print("[5] Esegui Full Scan")
        console.print("[6] WHOIS Explorer (Info Dominio)")
        console.print("[7] DNS Mapper (Cerca Sottodomini)")
        console.print("[0] Esci")

        choice = console.input("\n[bold cyan]ShadowDork > [/bold cyan]")

        if choice == '1':
            mapper = MetadataMapper()
            result = mapper.run()
            console.print(f"[green]{result}[/green]")


        elif choice == '2':
            email = console.input("Inserisci l'email da controllare: ")
            monitor = LeakMonitor()
            with console.status("[bold yellow]Interrogazione database leak in corso..."):
                leaks = monitor.run(email)

            if isinstance(leaks, list):
                console.print(f"\n[bold red]ATTENZIONE: Trovati {len(leaks)} leak per {email}![/bold red]")
                for leak in leaks:
                    console.print(f"[red]![/red] {leak}")
                # Opzionale: Aggiungi questi dati al report HTML
                generate_html_report(email, {"Leaks": leaks})
            else:
                console.print(f"[green]{leaks}[/green]")


        elif choice == '3':
            target = console.input("Inserisci il dominio o nome da analizzare: ")
            dorker = DorkEngine()
            results = dorker.run(target)
            console.print(f"\n[bold green]Analisi OSINT per: {target}[/bold green]")

            for name, link in results.items():
                # Questo crea un link cliccabile "nascosto" dietro il testo
                # Funziona su PyCharm, VS Code e Terminali moderni (Cmd/Ctrl + Click)
                console.print(f"[*] [link={link}]{name}[/link]")
                report_path = generate_html_report(target, results)
                console.print(f"\n[bold cyan]Report completo salvato in: {report_path}[/bold cyan]")

        elif choice == '4':
            console.print("[bold blue]\n--- USERNAME ANALYZER ---[/bold blue]")
            user_target = console.input("Inserisci lo Username da cercare: ")

            ua = UsernameAnalyzer()
            with console.status("[bold blue]Interrogazione piattaforme social..."):
                results = ua.run(user_target)

            if isinstance(results, list) and results:
                console.print(f"\n[green]Trovati {len(results)} match potenziali:[/green]")
                for acc in results:
                    console.print(f"[*] [bold]{acc['platform']}:[/bold] [link={acc['url']}]{acc['url']}[/link]")

                # Generiamo un mini-report dedicato
                from utils.helpers import generate_html_report
                report_path = generate_html_report(user_target, {f"Social {a['platform']}": a['url'] for a in results})
                console.print(f"\n[dim]Report salvato in: {report_path}[/dim]")
            else:
                console.print("[yellow]Nessun account trovato con i criteri di verifica attuali.[/yellow]")

        elif choice == '5':
            console.print("[bold magenta]\n--- AVVIO FULL SCAN ---[/bold magenta]")
            name_target = console.input("Inserisci Nome Cognome o Dominio: ")
            email_target = console.input("Inserisci Email per check leak: ")

            # 1. Dorking
            dorker = DorkEngine()
            dork_res = dorker.run(name_target)

            # 2. Leaks
            monitor = LeakMonitor()
            with console.status("[bold yellow]Scansione leak in corso..."):
                leak_res = monitor.run(email_target)

            user_target = console.input("Inserisci lo Username da cercare (es. nickname): ")

            # 3. Username Search
            ua = UsernameAnalyzer()
            with console.status("[bold blue]Ricerca profili social..."):
                user_res = ua.run(user_target)

            # 4. Update Report (passa anche user_res alla funzione)
            report_path = generate_full_report(f"{name_target}", dork_res, leak_res, user_res)


            console.print(Panel(f"""
        [bold green]Full Scan Completata![/bold green]
        ---------------------------------
        Dorks Generate: {len(dork_res)}
        Risultato Leak: {"Trovati" if isinstance(leak_res, list) else "Pulito"}
        Report: [bold cyan]{report_path}[/bold cyan]
        """, title="Risultati", expand=False))

            # Opzione per aprire subito il report su macOS
            import os
            os.system(f"open {report_path}")

        elif choice == '6':
            domain = console.input("Inserisci dominio: ")
            explorer = WhoisExplorer()
            res = explorer.run(domain)
            console.print_json(data=res)  # Rich formatta il dizionario automaticamente

        elif choice == '7':
            domain = console.input("Inserisci dominio (es: target.com): ")
            mapper = DNSMapper()
            with console.status("[bold green]Brute-forcing sottodomini..."):
                results = mapper.run(domain)

            if results:
                for r in results:
                    console.print(f"[bold green][+][/bold green] {r['subdomain']} -> {', '.join(r['ips'])}")
            else:
                console.print("[yellow]Nessun sottodominio comune trovato.[/yellow]")

        elif choice == '0':
            break


if __name__ == "__main__":
    main()