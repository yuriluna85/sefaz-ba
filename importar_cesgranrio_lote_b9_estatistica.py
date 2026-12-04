"""Fase B, lote B9: Estatística (Cesgranrio), aberto para a Fase E (apostila de Estatística e RLM).

Fontes:
- BNDES 2024, prova objetiva da manhã de 13/10/2024, Analista / Ciência de Dados (Prova 8), questões 39 (teorema
  de Bayes), 40 (correlação) e 41 (quartis e coeficiente de variação). Caderno em
  dados/cesgranrio_provas/bndes2024/objetiva_dados.pdf; gabarito final pelo leitor analise_gabaritos_cesgranrio.
- CNU 2024, prova da tarde, gabarito 1: bloco 2 (Prova 10, Tecnologia, Dados e Informação), questões 43 (histograma),
  48 (largura do intervalo de confiança) e 49 (desvio padrão e subdeclaração de renda); bloco 7 (Prova 15, Gestão
  Governamental e Administração Pública), questões 21 (propriedades de um estimador) e 28 (tipo de amostragem).
  Cadernos em dados/cesgranrio_provas/cnu2024/caderno_tarde_b2.pdf e caderno_tarde_b7.pdf; gabarito conferido em
  cnu2024_cadernos_unicos.json. Na questão 21, a fórmula do estimador foi transcrita em notação linear.

Uso: python importar_cesgranrio_lote_b9_estatistica.py   (idempotente)
"""
import json
import os
import shutil
import sys
from datetime import date

BASE = os.path.dirname(os.path.abspath(__file__))
ARQ = os.path.join(BASE, "questions.json")
PREFIXO = "cesg_b9_"
URL_BNDES = "https://www.bndes.gov.br/wps/portal/site/home/quem-somos/trabalhar-no-bndes/concursos-selecao-publica-2024"
URL_CNU = "https://www.gov.br/gestao/pt-br/concursonacional/caderno-de-provas-e-gabaritos"
EST = dict(subject="Estatística", category="general", cargos=["auditor_ti", "agente"], escopo="edital_ba_2022",
           banca="CESGRANRIO", nivel="superior", gabarito_oficial_conferido=True, gabarito_status="definitivo", lote="B9")
PROVAS_CNU = {2: "Prova 10, Tecnologia, Dados e Informação", 7: "Prova 15, Gestão Governamental e Administração Pública"}


def item(ident, certame, origem, source, topic, question, options, correct, explanation, option_explanations, fundamento):
    d = {"id": ident, "topic": topic, "source": source, "question": question, "options": options, "correct": correct,
         "explanation": explanation, "option_explanations": option_explanations, "fundamento": fundamento,
         "certame": certame, "origem": origem}
    d.update(EST)
    return d


def bndes(numero, *resto):
    return item(f"{PREFIXO}bndes2024_dados_{numero}", "BNDES 2024", URL_BNDES,
                f"Cesgranrio - BNDES (2024) - Analista / Ciência de Dados (Prova 8), questão {numero}", *resto)


def cnu(bloco, numero, *resto):
    return item(f"{PREFIXO}cnu2024_tarde_b{bloco}_{numero}", "CNU 2024", URL_CNU,
                f"Cesgranrio - CNU (2024) - Bloco {bloco}, prova da tarde ({PROVAS_CNU[bloco]}), gabarito 1, questão {numero}", *resto)


QUESTOES = [
    bndes(39, "Teorema de Bayes",
          "O teorema de Bayes é um mecanismo formal para atualizar probabilidades. Considere o caso de um analista de mercado que, após o encerramento de um pregão, pretende divulgar informações sobre a probabilidade de queda de determinada ação. O analista tinha uma previsão inicial de queda dessa ação de 10% e recebeu novas informações sobre a economia, no que diz respeito a um aumento da taxa de juros. O analista tem registros de que, quando houve queda nessa ação, em 20% das vezes essa queda foi precedida pelo aumento dos juros e de que, nos dias em que a ação esteve em alta, apenas em 5% das vezes elas foram precedidas pela notícia de aumento da taxa de juros.\n\nLevando-se em conta esse cenário, e com base no teorema de Bayes, a nova probabilidade de queda da ação será de",
          {"A": "45%", "B": "40%", "C": "33%", "D": "31%", "E": "29%"}, "D",
          "P(queda | juros) = P(queda) x P(juros | queda) / P(juros) = 0,10 x 0,20 / (0,10 x 0,20 + 0,90 x 0,05) = 0,020 / 0,065 = 0,3077, cerca de 31%.",
          {"A": "45% não sai do cálculo; o denominador (probabilidade total de alta dos juros) é 0,065.",
           "B": "40% seria 0,020 / 0,050, esquecendo parte do denominador.",
           "C": "33% resulta de arredondamento indevido ou de usar 0,06 no denominador.",
           "D": "Correta. 0,020 / (0,020 + 0,045) = 0,3077, ou seja, 31%.",
           "E": "29% não corresponde à razão entre 0,020 e 0,065."},
          "Teorema de Bayes e probabilidade total"),
    bndes(40, "Correlação versus regressão",
          "Quando se analisa a relação entre variáveis em estatística, é crucial entender as diferenças entre causalidade e correlação.\n\nEm uma análise de correlação,",
          {"A": "é necessário recorrer a considerações a priori ou teóricas.",
           "B": "é inexistente a premissa de que as variáveis são aleatórias.",
           "C": "existe uma simetria na maneira como as variáveis são tratadas.",
           "D": "determina-se qual é a variável explicativa e qual é a variável explicada.",
           "E": "há o objetivo de encontrar a causalidade entre duas variáveis."}, "C",
          "A correlação mede o grau de associação linear entre duas variáveis aleatórias e as trata de forma simétrica: r(X, Y) = r(Y, X). A distinção entre variável explicativa e explicada, e as considerações teóricas para defini-la, pertencem à análise de regressão.",
          {"A": "Considerações a priori ou teóricas servem para definir a direção da relação na regressão, não na correlação.",
           "B": "Na correlação, as duas variáveis são tratadas como aleatórias.",
           "C": "Correta. A correlação de X com Y é igual à de Y com X; nenhuma variável é privilegiada.",
           "D": "Separar variável explicativa e explicada é característica da regressão.",
           "E": "Correlação não estabelece causalidade."},
          "Gujarati, Econometria Básica, cap. 1 (regressão versus correlação)"),
    bndes(41, "Quartis e coeficiente de variação",
          "Considere um grupo de 600 funcionários de uma empresa que registram os seguintes valores com relação ao tempo de permanência em um curso de aperfeiçoamento:\n\nMédia = 9 dias\n1º Quartil = 5 dias\n3º Quartil = 15 dias\nCoeficiente de variação = 20%\n\nConsiderando-se essas informações, é possível concluir que",
          {"A": "160 funcionários ficam mais de 15 dias no curso.",
           "B": "180 funcionários ficam mais de 15 dias no curso.",
           "C": "350 funcionários permanecem entre 5 e 15 dias no curso.",
           "D": "360 funcionários permanecem entre 5 e 15 dias no curso.",
           "E": "o desvio padrão para o tempo de permanência no curso é 1,8."}, "E",
          "Coeficiente de variação = desvio padrão / média; logo desvio padrão = 0,20 x 9 = 1,8 dia. Pelos quartis, cerca de 25% (150 funcionários) ficam acima de 15 dias e cerca de 50% (300) ficam entre 5 e 15 dias, valores que não aparecem nas alternativas A a D.",
          {"A": "Acima do 3º quartil estão cerca de 25% de 600, ou seja, 150, e não 160.",
           "B": "180 corresponderia a 30%; acima do 3º quartil ficam 25%.",
           "C": "Entre o 1º e o 3º quartis ficam cerca de 50%, ou seja, 300.",
           "D": "360 corresponderia a 60%; entre os quartis ficam 50%.",
           "E": "Correta. 20% de 9 = 1,8."},
          "Separatrizes e coeficiente de variação (Bussab; Morettin, Estatística Básica)"),
    cnu(2, 43, "Histograma",
        "Um órgão governamental precisa analisar a distribuição da população por faixa salarial, a partir de dados individuais do imposto de renda anonimizados. Para isso, dividirá os salários em faixas, para gerar um gráfico que indique a quantidade de contribuintes cujo salário está dentro de cada uma dessas faixas.\n\nPara esse fim, a visualização gráfica mais adequada é o",
        {"A": "histograma", "B": "mapa de calor", "C": "gráfico de cascata", "D": "gráfico de dispersão", "E": "diagrama de caixa (boxplot)"}, "A",
        "O histograma mostra a frequência de uma variável contínua agrupada em classes (faixas), com barras contíguas cuja área é proporcional à frequência.",
        {"A": "Correta. Faixas de salário e contagem de contribuintes em cada uma: é a definição do histograma.",
         "B": "Mapa de calor cruza duas dimensões com intensidade de cor.",
         "C": "Gráfico de cascata mostra acréscimos e decréscimos sucessivos de um valor.",
         "D": "Gráfico de dispersão relaciona duas variáveis quantitativas.",
         "E": "O boxplot resume quartis e valores atípicos, sem a contagem por faixa."},
        "Gráficos para variáveis contínuas"),
    cnu(2, 48, "Largura do intervalo de confiança",
        "Na avaliação de políticas públicas, é muito comum que o impacto da política seja estimado por um intervalo de confiança. Assim, é possível incorporar à estimativa de impacto a incerteza que se tem a seu respeito. Nos casos em que se estima uma média populacional μ, o intervalo de confiança tem a forma a ≤ μ ≤ b, onde L = b - a é a largura do intervalo.\n\nA largura do intervalo de confiança para a média populacional pode ser reduzida",
        {"A": "aumentando-se a média amostral.", "B": "aumentando-se o desvio padrão populacional.",
         "C": "reduzindo-se o nível de significância.", "D": "reduzindo-se o nível de confiança do intervalo.",
         "E": "reduzindo-se o tamanho da amostra."}, "D",
        "A largura é L = 2 x z x σ / raiz(n). Ela diminui quando z diminui (menor nível de confiança), quando σ diminui ou quando n aumenta. A média amostral só desloca o intervalo.",
        {"A": "A média amostral é o centro do intervalo; não altera a largura.",
         "B": "Desvio padrão maior alarga o intervalo.",
         "C": "Reduzir o nível de significância aumenta o nível de confiança e alarga o intervalo.",
         "D": "Correta. Menor confiança, menor valor crítico z, intervalo mais estreito.",
         "E": "Amostra menor aumenta o erro padrão e alarga o intervalo."},
        "Intervalo de confiança para a média"),
    cnu(2, 49, "Desvio padrão e erro de medida",
        "O questionário básico do Censo 2022 trazia uma pergunta sobre o rendimento mensal do responsável pelo domicílio. Sabe-se que muitas pessoas não se sentem confortáveis revelando dados sobre renda. De fato, há evidências que sugerem que pessoas de alta renda tendem a declarar uma renda menor do que sua renda real e, analogamente, pessoas de baixa renda tendem a declarar rendas maiores do que as que realmente têm.\n\nO impacto desse fenômeno sobre a distribuição dos dados de rendimento mensal do responsável pelo domicílio é de",
        {"A": "aumentar sua média.", "B": "aumentar sua distância interquartílica.", "C": "aumentar o número de outliers.",
         "D": "reduzir seu desvio padrão.", "E": "reduzir sua covariância."}, "D",
        "Os valores extremos são declarados mais perto do centro: a renda alta cai e a baixa sobe. A distribuição fica mais concentrada, o que reduz a dispersão (desvio padrão).",
        {"A": "O efeito sobre a média é indeterminado: depende de quanto cada grupo distorce.",
         "B": "Aproximar os valores do centro tende a reduzir, e não aumentar, a distância interquartílica.",
         "C": "Com os extremos puxados para o centro, há menos valores atípicos.",
         "D": "Correta. Valores concentrados em torno do centro significam menor desvio padrão.",
         "E": "Covariância exige duas variáveis; o enunciado trata de uma só."},
        "Medidas de dispersão"),
    cnu(7, 21, "Propriedades de um estimador",
        "Seja uma população normalmente distribuída com média μ e variância σ². Um estimador para o parâmetro μ é definido como T = (X1 + 2X2 + 3X3 + 4X4) / 10.\n\nSobre o estimador T, conclui-se que",
        {"A": "T é não tendencioso e de variância mínima.", "B": "T é tendencioso com variância σ².",
         "C": "T tem distribuição normal com média μ e variância (1/10)σ².",
         "D": "T tem distribuição t-Student com 3 graus de liberdade.",
         "E": "T tem distribuição normal com média μ e variância (3/10)σ²."}, "E",
        "T é combinação linear de normais independentes, logo é normal. E(T) = (1 + 2 + 3 + 4) μ / 10 = μ (não tendencioso). Var(T) = (1 + 4 + 9 + 16) σ² / 100 = 30σ² / 100 = (3/10)σ².",
        {"A": "É não tendencioso, mas a média amostral tem variância σ²/4, menor que (3/10)σ²; T não é de variância mínima.",
         "B": "E(T) = μ, então T não é tendencioso, e sua variância é (3/10)σ².",
         "C": "A variância correta soma os quadrados dos pesos: 30/100 = 3/10.",
         "D": "Combinação linear de normais é normal, não t de Student.",
         "E": "Correta. Normal, média μ e variância (3/10)σ²."},
        "Propriedades de estimadores (Bussab; Morettin, Estatística Básica)"),
    cnu(7, 28, "Tipo de amostragem",
        "Uma equipe de pesquisadores em políticas públicas de saúde laboral deseja estimar a proporção de indivíduos de determinada população que estão sofrendo de problemas relacionados a burnout. A estimação será feita utilizando técnicas de Inferência Estatística.\n\nA equipe tem acesso a qualquer indivíduo dessa população, mas tem capacidade para coletar os dados de apenas uma parcela irrisória da população como um todo. A composição e as características gerais dessa população são totalmente desconhecidas.\n\nDiante desse cenário, a equipe de pesquisa deve fazer sua coleta de dados mediante um processo de amostragem",
        {"A": "censitária", "B": "aleatória simples", "C": "por cota", "D": "em bola de neve", "E": "de conveniência"}, "B",
        "Inferência estatística exige amostra probabilística. Sem informação sobre a composição da população, não há como estratificar nem definir cotas; com acesso a qualquer indivíduo, a aleatória simples é viável.",
        {"A": "Censo é a população inteira; a equipe só coleta uma parcela pequena.",
         "B": "Correta. Probabilística, viável com acesso a todos e sem exigir informação prévia sobre a população.",
         "C": "Cotas exigem conhecer a composição da população e não são probabilísticas.",
         "D": "Bola de neve serve a populações de difícil acesso e não é probabilística.",
         "E": "Conveniência não é probabilística e não sustenta inferência."},
        "Amostragem probabilística e não probabilística"),
]


def validar(q):
    letras = sorted(q["options"])
    assert letras == ["A", "B", "C", "D", "E"], f"{q['id']}: alternativas {letras}"
    assert sorted(q["option_explanations"]) == letras, f"{q['id']}: justificativas incompletas"
    assert q["option_explanations"][q["correct"]].startswith("Correta"), f"{q['id']}: justificativa do gabarito"
    for letra, texto in q["option_explanations"].items():
        if letra != q["correct"]:
            assert not texto.startswith("Correta"), f"{q['id']}: alternativa {letra} marcada como correta"


def conferir_gabarito_oficial():
    sys.path.insert(0, os.path.join(BASE, "dados", "cesgranrio_provas"))
    from analise_gabaritos_cesgranrio import segmentos_bndes
    segs, _ = segmentos_bndes()
    assert segs[8]["nome"].startswith("Prova 8")
    bndes_of = {36 + i: r for i, r in enumerate(segs[8]["respostas"])}
    with open(os.path.join(BASE, "dados", "cesgranrio_provas", "cnu2024_cadernos_unicos.json"), encoding="utf-8") as f:
        unicos = json.load(f)
    for q in QUESTOES:
        n = int(q["id"].rsplit("_", 1)[1])
        if "_bndes2024_" in q["id"]:
            oficial = bndes_of[n]
        else:
            bloco = int(q["id"].split("_b")[-1].split("_")[0])
            g = [c for c in unicos if c["turno"] == "tarde" and f"BLOCO {bloco} " in c["titulo"] + " " and "GABARITO 1" in c["titulo"]]
            assert len(g) == 1, (bloco, len(g))
            oficial = g[0]["respostas"][str(n)]
        assert oficial == q["correct"], f"{q['id']}: {q['correct']} x oficial {oficial}"


def main():
    with open(ARQ, encoding="utf-8") as f:
        banco = json.load(f)
    backup = os.path.join(BASE, f"questions.backup_{date.today():%Y%m%d}_antes_lote_b9.json")
    if not os.path.exists(backup):
        shutil.copyfile(ARQ, backup)
    for q in QUESTOES:
        validar(q)
    conferir_gabarito_oficial()
    ids = [q["id"] for q in QUESTOES]
    assert len(ids) == len(set(ids))
    restantes = [x for x in banco if not str(x.get("id", "")).startswith(PREFIXO)]
    banco_novo = restantes + QUESTOES
    with open(ARQ, "w", encoding="utf-8") as f:
        json.dump(banco_novo, f, ensure_ascii=False, indent=2)
    print(f"Lote B9 (Estatística): {len(QUESTOES)} questões (banco: {len(restantes)} -> {len(banco_novo)})")
    print(f"Backup: {os.path.basename(backup)}")


if __name__ == "__main__":
    main()
