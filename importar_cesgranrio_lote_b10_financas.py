"""Fase B, lote B10: Finanças Públicas e Orçamento (Cesgranrio), aberto para a Fase E (apostila de Finanças Públicas).

Fonte: CNU 2024, gabarito 1.
- Prova da manhã, Conhecimentos Gerais (mesmas 20 questões nos blocos 1 a 7): questões 4 (conteúdo da LDO), 5 (despesa
  de pessoal e RCL), 19 (estimar receita e fixar despesa) e 20 (limitações à execução orçamentária). Caderno em
  dados/cesgranrio_provas/cnu2024/caderno_manha_b2_gab1.pdf.
- Prova da tarde, bloco 6: questão 31 (orçamento-programa). Bloco 7 (Prova 15, Gestão Governamental e Administração
  Pública): 31 (despesas de capital), 33 (dívida fundada no passivo financeiro), 34 (LRF, art. 44), 36 (orçamento
  impositivo), 37 (função alocativa), 38 (orçamento de investimento das estatais) e 39 (descentralização de créditos).
Gabaritos conferidos em cnu2024_cadernos_unicos.json.

Uso: python importar_cesgranrio_lote_b10_financas.py   (idempotente)
"""
import json
import os
import shutil
from datetime import date

BASE = os.path.dirname(os.path.abspath(__file__))
ARQ = os.path.join(BASE, "questions.json")
PREFIXO = "cesg_b10_"
URL_CNU = "https://www.gov.br/gestao/pt-br/concursonacional/caderno-de-provas-e-gabaritos"
COMUM = dict(category="general", cargos=["auditor_ti", "agente"], escopo="edital_ba_2022", banca="CESGRANRIO",
             nivel="superior", gabarito_oficial_conferido=True, gabarito_status="definitivo", lote="B10",
             certame="CNU 2024", origem=URL_CNU)


def q(turno, bloco, numero, topic, question, options, correct, explanation, option_explanations, fundamento,
      subject="Finanças Públicas"):
    if turno == "manha":
        ident = f"{PREFIXO}cnu2024_manha_{numero}"
        source = f"Cesgranrio - CNU (2024) - Conhecimentos Gerais (blocos 1 a 7), prova da manhã, gabarito 1, questão {numero}"
    else:
        ident = f"{PREFIXO}cnu2024_tarde_b{bloco}_{numero}"
        source = f"Cesgranrio - CNU (2024) - Bloco {bloco}, prova da tarde, gabarito 1, questão {numero}"
    d = {"id": ident, "topic": topic, "source": source, "question": question, "options": options, "correct": correct,
         "explanation": explanation, "option_explanations": option_explanations, "fundamento": fundamento,
         "subject": subject, "_turno": turno, "_bloco": bloco}
    d.update(COMUM)
    return d


QUESTOES = [
    q("manha", 2, 4, "Conteúdo da LDO na LRF",
      "Considere o texto a seguir, que foi publicado na Agência Câmara de Notícias (adaptado).\n\n\"Entre as prioridades para o Orçamento de 2023, o projeto de lei destaca a agenda da primeira infância, que inclui construção de creches; ações voltadas à segurança hídrica; incentivo ao uso de energias renováveis; programas voltados para geração de emprego e renda; e investimentos plurianuais em andamento.\"\n\nO trecho acima faz referência a um instrumento de planejamento da Administração Pública que, além dos itens citados no texto, deve legalmente dispor também sobre",
      {"A": "limites para suplementações orçamentárias no exercício",
       "B": "diretrizes para criação de programas de duração continuada",
       "C": "critérios e programas para redução das desigualdades regionais",
       "D": "parâmetros específicos para execução do orçamento de áreas funcionais",
       "E": "normas para avaliação dos resultados dos programas financiados com recursos do orçamento"}, "E",
      "Prioridades para o orçamento do ano seguinte são conteúdo da LDO (art. 165, § 2º, da CF). A LRF (art. 4º, I, e) manda a LDO dispor também sobre normas de controle de custos e de avaliação dos resultados dos programas financiados com recursos dos orçamentos.",
      {"A": "O limite para abrir créditos suplementares é autorizado na própria LOA (art. 165, § 8º, da CF; art. 7º da Lei 4.320/1964).",
       "B": "Diretrizes, objetivos e metas para programas de duração continuada são conteúdo do PPA (art. 165, § 1º).",
       "C": "A redução das desigualdades inter-regionais é função dos orçamentos fiscal e de investimento da LOA, compatibilizados com o PPA (art. 165, § 7º).",
       "D": "Nenhuma norma exige da LDO parâmetros específicos por área funcional.",
       "E": "Correta. LRF, art. 4º, I, e."},
      "CF/1988, art. 165, § 2º; LC nº 101/2000, art. 4º, I, e"),
    q("manha", 2, 5, "Limite de despesa com pessoal e RCL",
      "Dados apresentados pelo Tesouro Nacional revelam que \"a despesa de pessoal do Poder Executivo Federal atingiu 18,9% da Receita Corrente Líquida (RCL) em 2022, uma redução de 2,9 pontos percentuais em relação a 2021, quando foi de 21,8% da RCL\".\n\nEsse resultado foi apurado após o encerramento do exercício de 2022 e sua análise indica que a(o)",
      {"A": "base de apuração do limite registrou um aumento significativo no período.",
       "B": "exclusão de despesas com pessoal terceirizado explica a redução do percentual.",
       "C": "margem em relação ao limite máximo representou maior folga fiscal em 2022.",
       "D": "valor apurado voltou, com a redução, a ficar abaixo do limite prudencial.",
       "E": "governo só pode aumentar seu gasto com pessoal se reduzir os percentuais apurados."}, "C",
      "O limite do Executivo federal é 40,9% da RCL (LRF, art. 20, I, c). Com 18,9%, a distância até o limite cresceu de 19,1 para 22,0 pontos: mais folga fiscal.",
      {"A": "A queda do percentual pode vir de aumento da RCL, de redução da despesa ou de ambos; o dado não permite afirmar que a RCL subiu muito.",
       "B": "Terceirização que substitui servidores entra como 'outras despesas de pessoal' (LRF, art. 18, § 1º); não há exclusão que explique a queda.",
       "C": "Correta. Percentual menor, mesma régua de 40,9%: margem maior.",
       "D": "O limite prudencial do Executivo federal é 95% de 40,9%, cerca de 38,9%; 21,8% e 18,9% sempre estiveram abaixo dele.",
       "E": "Não existe essa regra; enquanto estiver abaixo dos limites, o gasto pode crescer, observadas a LDO e a LOA."},
      "LC nº 101/2000, arts. 18 a 22"),
    q("manha", 2, 19, "Receita estimada e despesa fixada",
      "Orçamento público é o instrumento utilizado pelo Governo Federal para planejar a utilização do dinheiro arrecadado com os tributos.\n\nEssa ferramenta",
      {"A": "fixa as receitas que o Governo espera arrecadar, enquanto estima as despesas a serem efetuadas.",
       "B": "fixa tanto as receitas que o Governo espera arrecadar quanto as despesas a serem efetuadas.",
       "C": "estima tanto as receitas que o Governo espera arrecadar quanto as despesas a serem efetuadas.",
       "D": "estima as receitas que o Governo espera arrecadar, enquanto fixa as despesas a serem efetuadas.",
       "E": "estima às vezes e fixa às vezes as receitas, sem impor limites às despesas a serem efetuadas."}, "D",
      "A lei orçamentária estima a receita, porque a arrecadação depende da economia, e fixa a despesa, que é o limite autorizado de gasto (Lei 4.320/1964, art. 2º; CF, art. 165, § 8º).",
      {"A": "Inverte os verbos: a receita é estimada e a despesa é fixada.",
       "B": "A receita não é fixada; só pode ser prevista.",
       "C": "A despesa é fixada: é o teto autorizado.",
       "D": "Correta. Estima a receita e fixa a despesa.",
       "E": "A despesa fixada é justamente o limite imposto ao gasto."},
      "Lei nº 4.320/1964, art. 2º; CF/1988, art. 165, § 8º"),
    q("manha", 2, 20, "Limitação de empenho e execução orçamentária",
      "Um dos aspectos fundamentais para o êxito de uma política pública é a adequada alocação de recursos para seu financiamento, o que normalmente se refere à programação de créditos orçamentários e às condições para execução das despesas correspondentes.\n\nAs limitações à execução orçamentária ao longo do exercício",
      {"A": "podem afetar a previsibilidade, mas nunca a tempestividade da disponibilidade de recursos.",
       "B": "podem afetar a tempestividade, mas nunca a previsibilidade da disponibilidade de recursos.",
       "C": "podem afetar a tempestividade e a previsibilidade da disponibilidade de recursos.",
       "D": "não afetam nem a tempestividade nem a previsibilidade de recursos.",
       "E": "não afetam a gestão de políticas públicas financiadas pelo orçamento."}, "C",
      "A limitação de empenho e de movimentação financeira (contingenciamento, LRF, art. 9º) retém ou adia recursos já autorizados: o gestor não sabe se e quando receberá o dinheiro. Afeta a previsibilidade e a tempestividade.",
      {"A": "O contingenciamento também atrasa a liberação; afeta a tempestividade.",
       "B": "A incerteza sobre a liberação afeta também a previsibilidade.",
       "C": "Correta. As duas dimensões são afetadas.",
       "D": "Limitar a execução é, por definição, mexer na disponibilidade de recursos.",
       "E": "Programas com recursos contingenciados atrasam ou param."},
      "LC nº 101/2000, art. 9º"),
    q("tarde", 6, 31, "Orçamento-programa",
      "Como uma consequência do processo de desenvolvimento das práticas orçamentárias, o orçamento-programa ultrapassa a fronteira do orçamento como simples documento financeiro, aumentando sua dimensão.\n\nNesse sentido, ao estruturar a sua adoção, o gestor de um ente público deve levar em conta que o orçamento-programa",
      {"A": "deve ter foco direcionado ao controle dos objetos de gasto.",
       "B": "exige a identificação das alternativas viáveis para solucionar os problemas.",
       "C": "é planejado com ênfase no desempenho individualizado das instâncias da estrutura organizacional.",
       "D": "é um modelo que relativiza a quantificação de objetivos e a fixação de metas.",
       "E": "requer mecanismos de participação social para se legitimar."}, "B",
      "O orçamento-programa parte do diagnóstico dos problemas, identifica alternativas para resolvê-los, escolhe as mais viáveis e as organiza em programas com objetivos, metas quantificadas, custos e indicadores de avaliação.",
      {"A": "Controlar objetos de gasto (o que se compra) é a ênfase do orçamento tradicional.",
       "B": "Correta. Diagnóstico, alternativas e escolha são a base do orçamento-programa.",
       "C": "A ênfase é no programa e no resultado, que atravessam a estrutura organizacional, e não no desempenho de cada unidade.",
       "D": "O orçamento-programa exige quantificar objetivos e fixar metas.",
       "E": "Participação social caracteriza o orçamento participativo, não é requisito do orçamento-programa."},
      "Giacomoni, Orçamento Público (orçamento-programa); Lei nº 4.320/1964"),
    q("tarde", 7, 31, "Despesas de capital",
      "Uma repartição pública apresentava os seguintes saldos de despesas orçamentárias em 2023:\n\nTransferências Correntes: R$ 100.000,00\nTransferências de Capital: R$ 120.000,00\nInvestimentos: R$ 250.000,00\nDespesas de Custeio: R$ 270.000,00\nInversões Financeiras: R$ 300.000,00\n\nAs despesas de capital da repartição pública em 2023 foram de",
      {"A": "R$ 370.000,00", "B": "R$ 420.000,00", "C": "R$ 640.000,00", "D": "R$ 670.000,00", "E": "R$ 940.000,00"}, "D",
      "Pela Lei 4.320/1964 (art. 12), despesas de capital são investimentos, inversões financeiras e transferências de capital: 250.000 + 300.000 + 120.000 = 670.000. Custeio e transferências correntes são despesas correntes.",
      {"A": "370.000 = transferências de capital + investimentos; faltam as inversões financeiras.",
       "B": "420.000 = transferências de capital + inversões; faltam os investimentos.",
       "C": "640.000 inclui o custeio (corrente) e deixa de fora as inversões.",
       "D": "Correta. 120.000 + 250.000 + 300.000.",
       "E": "940.000 soma também o custeio, que é despesa corrente."},
      "Lei nº 4.320/1964, art. 12", subject="Contabilidade Pública"),
    q("tarde", 7, 33, "Dívida fundada no passivo financeiro",
      "Uma entidade do setor público apresentava em seu Balanço Patrimonial, no Quadro dos Ativos e Passivos Financeiros e Permanentes, dívidas fundadas. Uma parcela das dívidas fundadas era classificada como Passivo Financeiro, enquanto o restante era classificado como Passivo Permanente.\n\nA parcela da dívida fundada classificada como Passivo Financeiro",
      {"A": "depende de autorização legislativa para amortização ou resgate.",
       "B": "é devida a entidades que não são consideradas partes relacionadas.",
       "C": "foi utilizada para financiar projetos de curto prazo.",
       "D": "tem como contrapartida ativos classificados como financeiros.",
       "E": "teve execução orçamentária iniciada e está pendente de pagamento."}, "E",
      "Passivo financeiro reúne os compromissos cujo pagamento independe de autorização orçamentária (Lei 4.320/1964, art. 105, § 3º). A parcela da dívida fundada cuja amortização já foi empenhada passou pela execução orçamentária e aguarda pagamento; por isso é financeira. O restante, que ainda depende de autorização, é permanente.",
      {"A": "Depender de autorização legislativa é o critério do passivo permanente (art. 105, § 4º).",
       "B": "Partes relacionadas não são critério da Lei 4.320/1964.",
       "C": "O critério não é o prazo do projeto financiado, e sim a execução orçamentária.",
       "D": "A classificação do passivo não depende da contrapartida no ativo.",
       "E": "Correta. Empenhada e não paga: independe de nova autorização."},
      "Lei nº 4.320/1964, art. 105, §§ 3º e 4º; MCASP", subject="Contabilidade Pública"),
    q("tarde", 7, 34, "Receita de alienação de bens (LRF, art. 44)",
      "De acordo com a Lei de Responsabilidade Fiscal, é vedada a aplicação da receita de capital derivada da alienação de bens e direitos que integram o patrimônio público para o financiamento de despesa corrente, salvo se destinada por lei",
      {"A": "à abertura de créditos adicionais extraordinários",
       "B": "à compra de vacinas em épocas de epidemias",
       "C": "a despesas essenciais no primeiro ano de mandato do Presidente, Governador ou Prefeito Municipal",
       "D": "ao reforço da folha de pagamento de serviços considerados essenciais",
       "E": "aos regimes de previdência social, geral e próprio dos servidores públicos"}, "E",
      "LRF, art. 44: é vedada a aplicação da receita de capital derivada da alienação de bens e direitos para financiar despesa corrente, salvo se destinada por lei aos regimes de previdência social, geral e próprio dos servidores públicos. A regra preserva o patrimônio: vender bem para pagar custeio esvazia o ativo sem repor.",
      {"A": "Créditos extraordinários não são exceção do art. 44.",
       "B": "A LRF não traz exceção para compra de vacinas.",
       "C": "Não há exceção ligada ao ano de mandato.",
       "D": "Folha de pagamento é justamente despesa corrente vedada.",
       "E": "Correta. Única exceção do art. 44."},
      "LC nº 101/2000, art. 44"),
    q("tarde", 7, 36, "Orçamento impositivo",
      "O portal da Câmara dos Deputados define o orçamento impositivo como um novo princípio orçamentário a ser observado.\n\nO orçamento impositivo",
      {"A": "é uma autorização para gastar, é uma forma meramente autorizativa.",
       "B": "define o dever de execução das programações orçamentárias.",
       "C": "aplica-se apenas às chamadas despesas obrigatórias.",
       "D": "amplia o espaço para o contingenciamento de despesas por parte do Poder Executivo.",
       "E": "reduz a rigidez do orçamento público."}, "B",
      "O art. 165, § 10, da CF (EC 100/2019) diz que a administração tem o dever de executar as programações orçamentárias, adotando os meios e as medidas necessários para garantir a entrega de bens e serviços à sociedade. As emendas individuais e de bancada têm execução obrigatória (art. 166, §§ 9º a 12).",
      {"A": "Orçamento meramente autorizativo é o modelo que o impositivo substitui.",
       "B": "Correta. Dever de executar as programações.",
       "C": "Alcança também despesas discricionárias, como as emendas parlamentares.",
       "D": "Restringe o contingenciamento, que só cabe nos casos previstos (impedimento técnico ou limitação de empenho proporcional).",
       "E": "Aumenta a rigidez, porque reduz a margem de escolha do Executivo."},
      "CF/1988, art. 165, § 10, e art. 166, §§ 9º a 12 (EC 86/2015, EC 100/2019)"),
    q("tarde", 7, 37, "Função alocativa",
      "Dentre as funções/atribuições econômicas clássicas do Estado que possuem reflexos sobre o orçamento público, verifica-se a função alocativa.\n\nEssa função atua",
      {"A": "na política monetária.", "B": "no nível geral de preços.", "C": "nas falhas de mercado.",
       "D": "nas alterações da alíquota tributária.",
       "E": "nas obras públicas que visam absorver parcelas desempregadas de mão de obra."}, "C",
      "Na classificação de Musgrave, a função alocativa fornece bens e serviços que o mercado não provê ou provê mal, por causa de falhas de mercado (bens públicos, externalidades, monopólio natural, informação assimétrica).",
      {"A": "Política monetária é instrumento da função estabilizadora.",
       "B": "Controle do nível de preços (inflação) é função estabilizadora.",
       "C": "Correta. Corrigir falhas de mercado é a função alocativa.",
       "D": "Alíquotas são instrumento das funções distributiva e estabilizadora.",
       "E": "Obras para gerar emprego são política anticíclica: função estabilizadora."},
      "Musgrave, Teoria das Finanças Públicas"),
    q("tarde", 7, 38, "Orçamento de Investimento das Estatais",
      "Dentre os orçamentos que compõem a Lei Orçamentária Anual (LOA), verifica-se o Orçamento de Investimento das Estatais.\n\nNessa peça orçamentária,",
      {"A": "estão listados os valores das empresas estatais dependentes e independentes.",
       "B": "estão também listadas as receitas e despesas operacionais que serão submetidas a apreciação do legislativo.",
       "C": "são listados os investimentos cujas programações constam integralmente do Orçamento Fiscal e da Seguridade Social.",
       "D": "são listados os investimentos que são suportados ou que recebem recurso do orçamento fiscal.",
       "E": "são listados os investimentos relacionados às aquisições de bens componentes do ativo circulante, que envolvem arrendamento mercantil e às benfeitorias realizadas em bens da União."}, "D",
      "O Orçamento de Investimento (art. 165, § 5º, II) traz apenas os investimentos das estatais não dependentes, em que o ente detém a maioria do capital votante. Entre as fontes desses investimentos estão recursos do Tesouro, que saem do orçamento fiscal, por exemplo como participação em aumento de capital.",
      {"A": "Estatais dependentes integram os orçamentos fiscal e da seguridade, e não o de investimento.",
       "B": "Receitas e despesas operacionais das estatais não dependentes não passam pela LOA; só os investimentos.",
       "C": "As programações do orçamento de investimento não constam dos orçamentos fiscal e da seguridade.",
       "D": "Correta, conforme o gabarito oficial: os investimentos podem ser financiados com recursos do orçamento fiscal.",
       "E": "Os investimentos tratam de bens do ativo imobilizado, e não do ativo circulante."},
      "CF/1988, art. 165, § 5º, II; LDO da União (definição de investimento no orçamento das estatais)"),
    q("tarde", 7, 39, "Descentralização de créditos",
      "A execução orçamentária poderá processar-se mediante a descentralização de créditos. As dotações descentralizadas serão empregadas obrigatória e integralmente na consecução do objeto previsto pelo programa de trabalho pertinente, respeitada fielmente a classificação funcional programática.\n\nAs empresas públicas federais que não integrarem os orçamentos fiscal e da seguridade social, mas que executarem as atividades de agente financeiro governamental,",
      {"A": "poderão receber créditos em descentralização, viabilizando a consecução de objetivos previstos na lei orçamentária.",
       "B": "poderão receber créditos em descentralização, inviabilizando a consecução de objetivos previstos na lei orçamentária.",
       "C": "poderão ou não receber créditos em descentralização, a depender do lobby no Congresso e do ano orçamentário.",
       "D": "não poderão receber créditos em descentralização, viabilizando a consecução de objetivos previstos na lei orçamentária.",
       "E": "não poderão receber créditos em descentralização, inviabilizando a consecução de objetivos previstos na lei orçamentária."}, "A",
      "A norma federal de descentralização admite que empresa pública fora dos orçamentos fiscal e da seguridade, quando atua como agente financeiro do governo, receba créditos descentralizados para executar programas da lei orçamentária. A descentralização serve justamente para viabilizar esses objetivos.",
      {"A": "Correta. Pode receber, e isso viabiliza os objetivos da lei orçamentária.",
       "B": "Contradição: a descentralização existe para viabilizar, e não inviabilizar, os objetivos.",
       "C": "A regra é jurídica, e não dependente de 'lobby'.",
       "D": "A empresa que atua como agente financeiro pode receber créditos descentralizados.",
       "E": "Erra nas duas partes: pode receber e isso viabiliza os objetivos."},
      "Decreto federal sobre descentralização de créditos (texto reproduzido no enunciado; dispositivo a conferir)"),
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
        turno, bloco = item.pop("_turno"), item.pop("_bloco")
        g = [c for c in unicos if c["turno"] == turno and "GABARITO 1" in c["titulo"]
             and (f"BLOCO {bloco} " in c["titulo"] + " " or f"BLOCO {bloco} " in " ".join(c.get("repetido_em", [])) + " ")]
        assert len(g) == 1, (item["id"], len(g))
        n = item["id"].rsplit("_", 1)[1]
        assert g[0]["respostas"][n] == item["correct"], f"{item['id']}: {item['correct']} x oficial {g[0]['respostas'][n]}"


def main():
    with open(ARQ, encoding="utf-8") as f:
        banco = json.load(f)
    backup = os.path.join(BASE, f"questions.backup_{date.today():%Y%m%d}_antes_lote_b10.json")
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
    print(f"Lote B10 (Finanças Públicas, CNU 2024): {len(QUESTOES)} questões (banco: {len(restantes)} -> {len(banco_novo)})")
    print(f"Backup: {os.path.basename(backup)}")


if __name__ == "__main__":
    main()
