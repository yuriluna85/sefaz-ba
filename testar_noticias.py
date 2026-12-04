"""Teste ponta a ponta do filtro de Novidades do Concurso (Chromium via Playwright), em porta separada.

Confere que, ao trocar o seletor global de concurso (SEFAZ-BA, Receita Federal, Banco Central),
a lista de "Novidades do Concurso" mostra apenas notícias com a tag correspondente.
Uso: python testar_noticias.py
"""
import os
import subprocess
import sys
import time
import urllib.request

from playwright.sync_api import sync_playwright

BASE = os.path.dirname(os.path.abspath(__file__))
PORTA = 5079


def esperar_servidor():
    for _ in range(50):
        try:
            urllib.request.urlopen(f'http://127.0.0.1:{PORTA}/api/questions', timeout=1)
            return
        except Exception:
            time.sleep(0.2)
    raise RuntimeError('servidor não subiu')


def main():
    srv = subprocess.Popen(
        [sys.executable, '-c', f"import app; app.app.run(port={PORTA}, debug=False)"],
        cwd=BASE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        esperar_servidor()
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(f"http://127.0.0.1:{PORTA}/")
            page.wait_for_timeout(1000)

            checks = [
                ("btn-certame-sefaz", "SEFAZ-BA"),
                ("btn-certame-rfb", "Receita Federal"),
                ("btn-certame-bacen", "Banco Central"),
            ]
            for btn_id, tag_esperada in checks:
                page.click(f"#{btn_id}")
                page.wait_for_timeout(400)
                html = page.locator("#news-timeline-container").inner_html()
                outras_tags = [t for _, t in checks if t != tag_esperada]
                assert tag_esperada in html, f"Tag {tag_esperada} não apareceu após clicar em {btn_id}"
                for outra in outras_tags:
                    assert outra not in html, f"Tag indevida {outra} apareceu no filtro de {tag_esperada}"
                print(f"OK: {btn_id} mostra somente notícias de {tag_esperada}")

            print("\nTODOS OS TESTES DE FILTRO DE NOTÍCIAS PASSARAM.")
            browser.close()
    finally:
        srv.terminate()


if __name__ == "__main__":
    main()
