def generate_html_report(target, results, filename="data/output/dork_report.html"):
    html_content = f"<html><head><title>OSINT Report - {target}</title></head><body>"
    html_content += f"<h1>ShadowDork Report per: {target}</h1><ul>"

    for name, link in results.items():
        html_content += f"<li><a href='{link}' target='_blank'>{name}</a></li>"

    html_content += "</ul></body></html>"

    with open(filename, "w") as f:
        f.write(html_content)
    return filename


def generate_full_report(target_info, dork_results, leak_results, username_results,
                         filename="data/output/full_scan.html"):
    # Nota che ora 'username_results' è presente tra gli argomenti della funzione
    html = f"""
    <html>
    <head>
        <style>
            body {{ font-family: sans-serif; margin: 40px; background: #f4f4f9; }}
            .card {{ background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); margin-bottom: 20px; }}
            h1 {{ color: #2c3e50; }}
            h2 {{ color: #e74c3c; border-bottom: 2px solid #e74c3c; padding-bottom: 10px; }}
            a {{ color: #3498db; text-decoration: none; }}
            .leak-item {{ color: #c0392b; font-weight: bold; }}
        </style>
    </head>
    <body>
        <h1>ShadowDork Full OSINT Report</h1>
        <p><strong>Target:</strong> {target_info}</p>

        <div class="card">
            <h2>🔍 Google Dorks</h2>
            <ul>
                {"".join([f"<li><a href='{link}' target='_blank'>{name}</a></li>" for name, link in dork_results.items()])}
            </ul>
        </div>

        <div class="card">
            <h2>⚠️ Data Leaks</h2>
            <ul>
                {"".join([f"<li class='leak-item'>{leak}</li>" for leak in leak_results]) if isinstance(leak_results, list) else f"<li>{leak_results}</li>"}
            </ul>
        </div>

        <div class="card">
            <h2>📱 Account Social Trovati</h2>
            <ul>
                {"".join([f"<li>{acc['platform']}: <a href='{acc['url']}' target='_blank'>{acc['url']}</a></li>" for acc in username_results]) if isinstance(username_results, list) and username_results else "<li>Nessun account social trovato.</li>"}
            </ul>
        </div>
    </body>
    </html>
    """
    with open(filename, "w") as f:
        f.write(html)
    return filename