"""Fase B, lote B11: Auditoria, gestão de riscos (Cesgranrio), aberto para a Fase E (apostila de Auditoria).

Fontes:
- CNU 2024, prova da tarde, gabarito 1: bloco 2 (Prova 10), questão 1 (tratamento de riscos e nível de tolerância);
  bloco 6 (Prova 14, Setores Econômicos e Regulação), questão 16 (teste de hipótese em auditoria interna); bloco 7
  (Prova 15), questão 11 (gestão de riscos e governança pública). Gabaritos em cnu2024_cadernos_unicos.json. Na
  questão 1 do bloco 2, o mapa de calor do caderno foi descrito em texto; a posição de cada risco não é necessária
  para responder.

Uso: python importar_cesgranrio_lote_b11_auditoria.py   (idempotente)
"""
import json
import os
import shutil
from datetime import date

BASE = os.path.dirname(os.path.abspath(__file__))
ARQ = os.path.join(BASE, "questions.json")
PREFIXO = "cesg_b11_"
URL_CNU = "https://www.gov.br/gestao/pt-br/concursonacional/caderno-de-provas-e-gabaritos"
COMUM = dict(category="general", cargos=["auditor_ti", "agente"], banca="CESGRANRIO", nivel="superior",
             gabarito_oficial_conferido=True, gabarito_status="definitivo", lote="B11")


def cnu(bloco, numero, topic, question, options, correct, explanation, option_explanations, fundamento, subject, escopo):
    d = {"id": f"{PREFIXO}cnu2024_tarde_b{bloco}_{numero}", "topic": topic,
         "source": f"Cesgranrio - CNU (2024) - Bloco {bloco}, prova da tarde, gabarito 1, questão {numero}",
         "question": question, "options": options, "correct": correct, "explanation": explanation,
         "option_explanations": option_explanations, "fundamento": fundamento, "subject": subject, "escopo": escopo,
         "certame": "CNU 2024", "origem": URL_CNU}
    d.update(COMUM)
    return d


QUESTOES = [
    cnu(2, 1, "Tratamento de riscos e nível de tolerância",
        "Em um esforço para implementar a sua política de gestão de riscos, uma entidade pública optou por iniciar o processo de identificação e avaliação de riscos que estejam associados aos seus sete projetos estratégicos definidos para o quadriênio. Para os riscos identificados, foi gerado um mapa de calor que cruza probabilidade (de Muito Baixa [1] a Muito Alta [5]) e impacto (de Muito Baixo [1] a Muito Alto [5]), com os riscos R1 a R7 distribuídos em diferentes posições. (No caderno, o mapa aparece como figura; a posição de cada risco não é necessária para responder.)\n\nConsiderando-se os principais referenciais de gestão de riscos e o mapa de calor apresentado, a entidade deve tratar os riscos identificados",
        {"A": "que forem priorizados pelo comitê de auditoria.",
         "B": "relativos aos projetos com menor nível de controle.",
         "C": "situados acima do nível de tolerância definido pela entidade.",
         "D": "indistintamente, por se referirem a projetos estratégicos da entidade.",
         "E": "com níveis médios de probabilidade e impacto, em caráter facultativo."}, "C",
        "Nos referenciais de gestão de riscos (ISO 31000, COSO ERM, modelos do TCU), a entidade define seu apetite e sua tolerância a riscos; os riscos cujo nível (probabilidade x impacto) fica acima da tolerância exigem tratamento, e os demais podem ser aceitos e monitorados.",
        {"A": "A priorização cabe à gestão, conforme o apetite a risco; o comitê de auditoria supervisiona, não define o tratamento.",
         "B": "O critério é o nível do risco em relação à tolerância, e não o nível de controle do projeto.",
         "C": "Correta. Risco acima da tolerância é tratado; abaixo, aceito e monitorado.",
         "D": "Tratar todos os riscos indistintamente ignora a priorização, que é o objetivo do mapa de calor.",
         "E": "Riscos médios podem estar acima ou abaixo da tolerância; o tratamento não é facultativo quando a ultrapassam."},
        "ABNT NBR ISO 31000:2018; COSO ERM (2017); TCU, Referencial Básico de Gestão de Riscos (2018)",
        "Auditoria Fiscal", "correlato"),
    cnu(6, 16, "Teste de hipótese para proporção em auditoria interna",
        "O Instituto de Seguridade Social de determinado país, no âmbito de uma auditoria interna, coletou uma amostra de 100 processos de concessão de aposentadoria por invalidez e constatou que, em 16 desses processos, a aposentadoria foi indevidamente concedida. Essa estatística causou surpresa à instituição, que sempre acreditou que o percentual de processos de aposentadorias por invalidez indevidamente concedidas era de, aproximadamente, 10%, portanto bem abaixo dos 16% encontrados pela auditoria.\n\nAdotando-se um nível de significância de 5%, existem motivos para se acreditar que o percentual de aposentadorias por invalidez indevidamente concedidas é maior do que 10%?\n\nDado: extrato da tabela da distribuição normal padrão: P(Z < -1,28) = 10%; P(Z < -1,64) = 5%; P(Z < -1,96) = 2,5%.",
        {"A": "Sim, uma vez que a estatística do teste supera o valor crítico para essa estatística, 1,96.",
         "B": "Sim, uma vez que a estatística do teste supera o valor crítico para essa estatística, 1,64.",
         "C": "Não, uma vez que a estatística do teste supera o valor crítico para essa estatística, 1,96.",
         "D": "Não, uma vez que a estatística do teste supera o valor crítico para essa estatística, 1,64.",
         "E": "Não, uma vez que a estatística do teste supera o valor crítico para essa estatística, 1,28."}, "B",
        "H0: p = 0,10; H1: p > 0,10 (teste unilateral à direita). z = (0,16 - 0,10) / raiz(0,10 x 0,90 / 100) = 0,06 / 0,03 = 2,0. Com 5% unilateral, o valor crítico é 1,64; como 2,0 > 1,64, rejeita-se H0: há evidência de que o percentual é maior que 10%.",
        {"A": "1,96 é o valor crítico bilateral a 5%; a pergunta ('maior do que') pede teste unilateral.",
         "B": "Correta. z = 2,0 supera o crítico unilateral 1,64.",
         "C": "Se a estatística supera o valor crítico, a conclusão é 'sim' (rejeitar H0).",
         "D": "A estatística supera 1,64, então a resposta é 'sim'.",
         "E": "1,28 corresponde a 10% de significância, e a conclusão também seria 'sim'."},
        "Teste de hipótese para proporção (Bussab; Morettin, Estatística Básica)", "Estatística", "edital_ba_2022"),
    cnu(7, 11, "Gestão de riscos e governança pública",
        "Por ser um processo sistemático para identificar, avaliar, monitorar e responder aos gargalos que reduzem as chances de alcance dos objetivos estratégicos de determinada ação política, a gestão de riscos é fundamental para a",
        {"A": "ampliação das políticas públicas e da burocracia estatal",
         "B": "formação de stakeholders e lideranças comunitárias",
         "C": "gestão governamental e a governança pública",
         "D": "informatização das Prefeituras e dos comitês populares",
         "E": "qualificação dos eleitores e formadores de opinião"}, "C",
        "A gestão de riscos é um dos mecanismos da governança pública: apoia a tomada de decisão e o alcance dos objetivos. O Decreto nº 9.203/2017 inclui a gestão de riscos entre as diretrizes da governança da administração federal, e a Instrução Normativa Conjunta MP/CGU nº 1/2016 trata de controles internos, riscos e governança.",
        {"A": "Gestão de riscos não visa ampliar políticas nem a burocracia, e sim aumentar a chance de alcançar objetivos.",
         "B": "Formar lideranças não é finalidade da gestão de riscos.",
         "C": "Correta. Gestão de riscos é instrumento de gestão e de governança pública.",
         "D": "Informatização não é o objeto da gestão de riscos.",
         "E": "Qualificar eleitores não tem relação com gestão de riscos."},
        "Decreto nº 9.203/2017; Instrução Normativa Conjunta MP/CGU nº 1/2016", "Auditoria Fiscal", "correlato"),
]


def validar(item):
    letras = sorted(item["options"])
    assert letras == ["A", "B", "C", "D", "E"], f"{item['id']}: alternativas {letras}"
    assert sorted(item["option_explanations"]) == letras, f"{item['id']}: justificativas incompletas"
    assert item["option_explanations"][item["correct"]].startswith("Correta"), f"{item['id']}: justificativa do gabarito"
    for letra, texto in item["option_explanations"].items():
        if letra != item["correct"]:
            assert not texto.startswith("Correta"), f"{item['id']}: alternativa {letra} marcada como correta"


def conferir_gabarito_oficial():
    with open(os.path.join(BASE, "dados", "cesgranrio_provas", "cnu2024_cadernos_unicos.json"), encoding="utf-8") as f:
        unicos = json.load(f)
    for item in QUESTOES:
        n = int(item["id"].rsplit("_", 1)[1])
        bloco = int(item["id"].split("_tarde_b")[1].split("_")[0])
        g = [c for c in unicos if c["turno"] == "tarde" and f"BLOCO {bloco} " in c["titulo"] + " " and "GABARITO 1" in c["titulo"]]
        assert len(g) == 1, (bloco, len(g))
        oficial = g[0]["respostas"][str(n)]
        assert oficial == item["correct"], f"{item['id']}: {item['correct']} x oficial {oficial}"


def main():
    with open(ARQ, encoding="utf-8") as f:
        banco = json.load(f)
    backup = os.path.join(BASE, f"questions.backup_{date.today():%Y%m%d}_antes_lote_b11.json")
    if not os.path.exists(backup):
        shutil.copyfile(ARQ, backup)
    for item in QUESTOES:
        validar(item)
    conferir_gabarito_oficial()
    ids = [i["id"] for i in QUESTOES]
    assert len(ids) == len(set(ids))
    restantes = [x for x in banco if not str(x.get("id", "")).startswith(PREFIXO)]
    banco_novo = restantes + QUESTOES
    with open(ARQ, "w", encoding="utf-8") as f:
        json.dump(banco_novo, f, ensure_ascii=False, indent=2)
    print(f"Lote B11 (Auditoria e riscos): {len(QUESTOES)} questões (banco: {len(restantes)} -> {len(banco_novo)})")
    print(f"Backup: {os.path.basename(backup)}")


if __name__ == "__main__":
    main()
