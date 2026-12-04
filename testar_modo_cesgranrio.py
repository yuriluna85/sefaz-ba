"""Teste ponta a ponta da Fase C (PLANO_MODO_CESGRANRIO.md), Chromium via Playwright, porta separada.

Confere:
1. o simulado abre no "Padrão Cesgranrio (reais primeiro)";
2. nenhum item Certo/Errado entra no simulado, em nenhum modo ou banca;
3. no padrão Cesgranrio, as questões reais da banca vêm primeiro;
4. as alternativas aparecem na ordem original do banco (sem embaralhar);
5. o resultado da prova traz desempenho por banca de origem e as letras do gabarito;
6. a página Treino Certo/Errado mostra todos os itens de duas opções do cargo e corrige cada item.
Uso: python testar_modo_cesgranrio.py
"""
import json
import os
import subprocess
import sys
import time
import urllib.request

from playwright.sync_api import sync_playwright

BASE = os.path.dirname(os.path.abspath(__file__))
PORTA = 5091
ORIG = json.load(open(os.path.join(BASE, "questions.json"), encoding="utf-8"))
POR_ID = {o["id"]: o for o in ORIG}


def esperar_servidor():
    for _ in range(50):
        try:
            urllib.request.urlopen(f"http://127.0.0.1:{PORTA}/api/questions", timeout=1)
            return
        except Exception:
            time.sleep(0.2)
    raise RuntimeError("servidor não subiu")


def contar(cargo, filtro):
    return sum(1 for o in ORIG if o.get("disponivel", True) and cargo in o.get("cargos", []) and filtro(o))


def main():
    srv = subprocess.Popen([sys.executable, "-c", f"import app; app.app.run(port={PORTA}, debug=False)"],
                           cwd=BASE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        esperar_servidor()
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            erros = []
            page.on("pageerror", lambda e: erros.append(str(e)))
            page.goto(f"http://127.0.0.1:{PORTA}/")
            page.wait_for_function('typeof allQuestions !== "undefined" && allQuestions.length > 0')
            page.click('[data-tab="simulados"]')
            page.click("#btn-simulado-ti")
            page.wait_for_timeout(300)

            ativo = page.locator("button.setup-opt-btn.active", has_text="Padrão Cesgranrio")
            assert ativo.count() == 1, "o simulado deveria abrir no Padrão Cesgranrio"
            print("OK: simulado abre no Padrão Cesgranrio (reais primeiro)")

            # 2. nenhum Certo/Errado em nenhuma combinação
            for cat in ("ti", "general"):
                for banca in ("padrao", "cesgranrio", "todas"):
                    for modo in ("estudo", "prova"):
                        n2 = page.evaluate(
                            f"quizBanca='{banca}'; quizModo='{modo}'; questoesDoSimulado('{cat}').filter(q => Object.keys(q.options).length < 5).length")
                        assert n2 == 0, f"{cat}/{banca}/{modo}: {n2} itens com menos de cinco alternativas"
            print("OK: nenhum item Certo/Errado no simulado (2 cargos x 3 opções de banca x 2 modos)")

            # 3 e 4. padrão Cesgranrio, 20 questões aleatórias: as reais vêm primeiro e na ordem original
            page.evaluate("quizBanca='padrao'; quizModo='estudo'; quizCategory='ti'; quizSize='20'; quizOrder='random'; launchSimuladoWithConfig();")
            lista = page.evaluate("activeQuizQuestions.map(q => ({id: q.id, banca: q.banca || '', chaves: Object.keys(q.options), opcoes: q.options, correct: q.correct}))")
            n_cesg_ti = contar("auditor_ti", lambda o: o.get("banca") == "CESGRANRIO" and len(o["options"]) >= 5)
            esperado_reais = min(20, n_cesg_ti)
            assert all(q["banca"] == "CESGRANRIO" for q in lista[:esperado_reais]), "questões reais da Cesgranrio não vieram primeiro"
            for q in lista:
                o = POR_ID[q["id"]]
                assert q["opcoes"] == o["options"] and q["correct"] == o["correct"], f"{q['id']}: alternativas embaralhadas ou gabarito alterado"
            print(f"OK: padrão Cesgranrio trouxe {esperado_reais} reais da banca primeiro, alternativas na ordem original")

            # 5. resultado da prova com blocos por banca e letras
            page.evaluate("startSimulado('ti')")
            page.click('button.setup-opt-btn:has-text("10 Questões")')
            page.click('button.setup-opt-btn:has-text("Prova cronometrada")')
            page.click(".start-quiz-btn")
            page.wait_for_timeout(300)
            for _ in range(10):
                badge = page.locator(".quiz-meta-info").inner_text()
                assert "Treino de conteúdo" not in badge, "questão real marcada como treino de conteúdo"
                page.locator(".quiz-option").first.click()
                page.click("#quiz-action-btn")
            resumo = page.locator(".prova-resumo").inner_text()
            assert "Desempenho por banca de origem" in resumo and "Cesgranrio" in resumo, "resultado sem bloco por banca"
            assert "Letras do gabarito neste simulado" in resumo, "resultado sem distribuição de letras"
            assert page.locator(".prova-letras li").count() == 5
            print("OK: resultado da prova traz desempenho por banca de origem e letras do gabarito")

            # 6. Treino Certo/Errado
            for cat, cargo in (("ti", "auditor_ti"), ("general", "agente")):
                page.click('[data-tab="treino-ce"]')
                page.click(f"#btn-treino-ce-{cat}")
                page.wait_for_timeout(200)
                esperado = contar(cargo, lambda o: len(o["options"]) == 2)
                n = page.evaluate("treinoCE.lista.length")
                assert n == esperado, f"treino {cat}: {n} itens, esperado {esperado}"
                assert page.locator("#treino-ce-card .quiz-option").count() == 2
                q = page.evaluate("treinoCE.lista[treinoCE.idx]")
                errada = "E" if q["correct"] == "C" else "C"
                page.click(f"#treino-opt-{errada}")
                titulo = page.inner_text("#treino-ce-titulo")
                assert "Gabarito:" in titulo, f"treino não mostrou o gabarito: {titulo}"
                assert page.locator(f"#treino-opt-{q['correct']}.correct-answer").count() == 1
                page.click("#treino-ce-proximo")
                assert page.evaluate("treinoCE.idx") == 1
                q2 = page.evaluate("treinoCE.lista[treinoCE.idx]")
                page.click(f"#treino-opt-{q2['correct']}")
                assert "Você acertou" in page.inner_text("#treino-ce-titulo")
                print(f"OK: Treino Certo/Errado ({cat}) com {n} itens, corrige erro e acerto e avança")

            assert page.locator('[data-tab="treino-ce"]').count() == 1, "aba Treino Certo/Errado ausente no menu"
            assert not erros, f"erros de JavaScript: {erros[:3]}"
            print("\nTODOS OS TESTES DO MODO CESGRANRIO PASSARAM.")
            browser.close()
    finally:
        srv.terminate()


if __name__ == "__main__":
    main()
