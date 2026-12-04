"""Teste ponta a ponta das discursivas (Chromium via Playwright), porta separada.

Percorre todas as discursivas das duas trilhas, abre o espelho de cada uma e confere:
- nenhum erro de JavaScript e nenhum "undefined" ou "[object Object]" na tela;
- as discursivas reais da Cesgranrio vêm primeiro;
- o espelho mostra todos os critérios (formato original, da SEFAZ-CE e da Cesgranrio);
- as reais da Cesgranrio exibem formato, valor e "Padrão de resposta oficial da banca".
Uso: python testar_discursivas.py
"""
import json
import os
import subprocess
import sys
import time
import urllib.request

from playwright.sync_api import sync_playwright

BASE = os.path.dirname(os.path.abspath(__file__))
PORTA = 5093
DISC = json.load(open(os.path.join(BASE, "discursivas.json"), encoding="utf-8"))


def n_criterios(d):
    if isinstance(d.get("criteria"), dict):
        return len(d["criteria"])
    return len(d.get("criterios_avaliacao") or [])


def main():
    srv = subprocess.Popen([sys.executable, "-c", f"import app; app.app.run(port={PORTA}, debug=False)"],
                           cwd=BASE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    falhas = []
    vistos = 0
    try:
        for _ in range(50):
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{PORTA}/api/questions", timeout=1)
                break
            except Exception:
                time.sleep(0.2)
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page()
            erros = []
            pg.on("pageerror", lambda e: erros.append(str(e)))
            pg.goto(f"http://127.0.0.1:{PORTA}/")
            pg.wait_for_function('typeof allDiscursivas !== "undefined" && allDiscursivas.length > 0')
            pg.click('[data-tab="simulados"]')
            pg.click("#btn-quiz-disc")
            for cat, botao in (("ti", "#btn-discursiva-ti"), ("general", "#btn-discursiva-brother")):
                pg.click(botao)
                pg.wait_for_timeout(150)
                lista = [d for d in DISC if d["category"] == cat]
                ordem = pg.evaluate("activeDiscursivaList.map(d => d.id)")
                n_cesg = sum(1 for d in lista if d.get("banca") == "CESGRANRIO")
                if any(DISC_POR_ID[i].get("banca") != "CESGRANRIO" for i in ordem[:n_cesg]):
                    falhas.append((cat, "discursivas da Cesgranrio não vieram primeiro"))
                for i, ident in enumerate(ordem):
                    d = DISC_POR_ID[ident]
                    pg.click("#discursiva-action-btn")  # abre o espelho
                    texto = pg.inner_text("#discursiva-card")
                    if "undefined" in texto or "[object Object]" in texto:
                        falhas.append((ident, "texto com undefined ou [object Object]"))
                    if pg.locator("#discursiva-card .criteria-item").count() != max(1, n_criterios(d)):
                        falhas.append((ident, "critérios incompletos no espelho"))
                    if d.get("banca") == "CESGRANRIO":
                        if "Padrão de resposta oficial da banca" not in texto or "Formato:" not in texto or "Valor:" not in texto:
                            falhas.append((ident, "discursiva Cesgranrio sem formato, valor ou rótulo de padrão oficial"))
                    vistos += 1
                    if i + 1 < len(ordem):
                        pg.click("#discursiva-action-btn")  # próxima
            if erros:
                falhas.append(("js", erros[:3]))
            b.close()
    finally:
        srv.terminate()
    print(f"discursivas verificadas: {vistos}; falhas: {len(falhas)}")
    for f in falhas[:15]:
        print("  ", f)
    if not falhas:
        print("\nTODOS OS TESTES DAS DISCURSIVAS PASSARAM.")
    return 1 if falhas else 0


DISC_POR_ID = {d["id"]: d for d in DISC}

if __name__ == "__main__":
    sys.exit(main())
