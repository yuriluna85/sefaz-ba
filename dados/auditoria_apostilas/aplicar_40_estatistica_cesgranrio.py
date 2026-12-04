"""Fase E do PLANO_MODO_CESGRANRIO.md: apostila de Estatística e RLM.

1. Correções da releitura de 03/12/2026: t de Student descrita como restrita a "amostra pequena (n < 30)" (vale sempre
   que a variância populacional é desconhecida e estimada, com população normal); mnemônico informal do p-valor;
   menção a FGV e CEBRASPE sem fonte; travessões em hífen intercalando explicações; exclamações e caixa alta em dicas.
2. Acréscimos ligados às 16 questões reais da Cesgranrio no banco (12 de Estatística, 8 delas do lote B9 importado
   nesta revisão, e 4 de Matemática Financeira): Bayes com probabilidade total, probabilidades proporcionais,
   contagem por quartis, coeficiente de variação na comparação de variáveis, dispersão e erro de medida,
   correlação versus regressão, tipos de variáveis, histograma, escolha da amostragem, propriedades de estimadores,
   largura do intervalo de confiança, leitura de tabela e valor atípico, juros do SAC, Price com carência e TIR.
   Seções novas 21 ("Como a Cesgranrio cobra") e 22 (referências, refeita a partir da antiga 21).
Idempotente. Relatório: dados/auditoria_apostilas/40_estatistica_cesgranrio.md
Uso (na pasta do app): python dados/auditoria_apostilas/aplicar_40_estatistica_cesgranrio.py
"""
import json
import os
import shutil
import sys

APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARQ = os.path.join(APP, "apostilas_conteudo.json")
BACKUP = os.path.join(APP, "apostilas_conteudo.backup_20261203_antes_estatistica.json")
with open(ARQ, encoding="utf-8") as f:
    dados = json.load(f)
ap = next(a for a in dados if a["title"] == "Manual: Estatística e RLM")
S = ap["sections"]

if any(s["title"].startswith("21. Como a Cesgranrio") for s in S):
    print("Apostila de Estatística e RLM já atualizada para a Cesgranrio; nada a fazer.")
    sys.exit(0)

if not os.path.exists(BACKUP):
    shutil.copyfile(ARQ, BACKUP)


def sec(inicio):
    return next(s for s in S if s["title"].startswith(inicio))


def bul(secao, inicio):
    return next(b for b in secao["bullets"] if b[0].strip().startswith(inicio))


def trocar(txt, velho, novo):
    assert velho in txt, "trecho não encontrado: " + velho[:80]
    return txt.replace(velho, novo)


# ------------------------------------------------------------ dicas: exclamação final e "Alerta de Prova - "
for s in S:
    tip = s.get("tip")
    if tip:
        tip[0] = tip[0].replace("Alerta de Prova - ", "Alerta de Prova: ")
        if tip[1].rstrip().endswith("!"):
            tip[1] = tip[1].rstrip()[:-1] + "."

# ------------------------------------------------------------ 2. bancas e travessões
s2 = sec("2. Equivalências")
s2["content"] = trocar(s2["content"], "constitui o núcleo prático de resolução de questões de bancas como FGV e CEBRASPE.",
                       "constitui o núcleo prático das questões de lógica de concursos.")
b = bul(s2, "Negação da Condicional")
b[0] = "Negação da Condicional: Regra do MANÉ"
b = bul(s2, "Validade de Argumentos")
b[1] = trocar(b[1], "(p -> q, q, logo p - Argumento INVÁLIDO)", "(p -> q, q, logo p), argumento inválido")
s2["tip"][0] = "Alerta de Prova: Negação de 'Todo'"

# ------------------------------------------------------------ 4. Bayes e probabilidades proporcionais
s4 = sec("4. Teoria das Probabilidades")
s4["bullets"].append([
    "Bayes Passo a Passo",
    "Monte primeiro o denominador pela probabilidade total. Exemplo (BNDES 2024, Ciência de Dados, 39): P(queda) = 0,10; P(juros | queda) "
    "= 0,20; P(juros | alta) = 0,05. P(juros) = 0,10 x 0,20 + 0,90 x 0,05 = 0,020 + 0,045 = 0,065. P(queda | juros) = 0,020 / 0,065 = "
    "0,3077, cerca de 31%. A evidência triplicou a probabilidade inicial de 10%."])
s4["bullets"].append([
    "Probabilidades Proporcionais",
    "Quando o enunciado dá razões entre probabilidades de eventos que esgotam o espaço amostral, escreva todas em função de uma e "
    "iguale a soma a 1. Exemplo (BNDES 2024, Economia, 48): P(Y) = P(W) = 2 P(Z); 2z + 2z + z = 1, z = 0,2; P(Y ou Z) = 0,4 + 0,2 = 60%."])
s4["tip"][1] = s4["tip"][1].replace("NUNCA podem ser independentes", "não podem ser independentes")

# ------------------------------------------------------------ 5. quartis em contagem
s5 = sec("5. Estatística Descritiva: Medidas de Tendência")
b = bul(s5, "Mediana (Md)")
b[1] = b[1].replace("É uma medida de posição ROBUSTA, pois NÃO é afetada", "É uma medida de posição robusta, pouco afetada")
s5["bullets"].append([
    "Quartis Contam Observações",
    "Abaixo de Q1 ficam cerca de 25% dos dados; entre Q1 e Q3, cerca de 50%; acima de Q3, cerca de 25%. Com 600 funcionários, Q1 = 5 e "
    "Q3 = 15 dias, cerca de 150 ficam mais de 15 dias e cerca de 300 entre 5 e 15 (BNDES 2024, Ciência de Dados, 41, em que o gabarito era "
    "o desvio padrão: 20% de 9 = 1,8)."])

# ------------------------------------------------------------ 6. CV, dispersão, correlação
s6 = sec("6. Estatística Descritiva: Medidas de Dispersão")
s6["bullets"].append([
    "Comparar Variação de Variáveis Diferentes",
    "Com médias ou unidades diferentes, compara-se pelo coeficiente de variação, e não pelo desvio padrão. Exemplo (BNDES 2024, "
    "Conhecimentos Básicos, 15): salário com média 500 e desvio 50 (CV = 10%); hora extra com média 100 e desvio 20 (CV = 20%). A hora "
    "extra variou mais, embora tenha desvio padrão menor."])
s6["bullets"].append([
    "Dispersão e Erro de Medida",
    "Se valores altos são declarados para baixo e valores baixos para cima, os dados se concentram em torno do centro e o desvio padrão "
    "diminui (CNU 2024, bloco 2, tarde, 49, sobre a renda declarada no Censo 2022). O efeito sobre a média depende do tamanho de cada distorção."])
s6["bullets"].append([
    "Correlação Não é Regressão",
    "A correlação trata as duas variáveis de forma simétrica, r(X, Y) = r(Y, X), e supõe ambas aleatórias. A regressão escolhe uma "
    "variável explicada e outra explicativa, com base em teoria. Nenhuma das duas, sozinha, prova causalidade (BNDES 2024, Ciência de Dados, 40)."])
s6["tip"][1] = s6["tip"][1].replace("exatamente 10%.", "10%.")

# ------------------------------------------------------------ 8. t de Student
s8 = sec("8. Distribuição Normal")
b = bul(s8, "Distribuições Derivadas")
b[1] = trocar(b[1], "Utilizada na inferência de médias quando a variância populacional sigma^2 é desconhecida e a amostra é pequena (n < 30), convergindo para a Normal quando os graus de liberdade aumentam.",
              "Utilizada na inferência de médias quando a variância populacional sigma^2 é desconhecida e estimada por s^2, com população "
              "normal, com n - 1 graus de liberdade. Converge para a Normal quando os graus de liberdade aumentam; por isso, em amostras grandes, "
              "muitos livros aceitam o valor crítico de Z.")

# ------------------------------------------------------------ 9. erros e p-valor
s9 = sec("9. Inferência Estatística")
b = bul(s9, "Erros de Decisão")
b[1] = trocar(b[1], "(Falso Positivo - autuar um contribuinte inocente)", "(falso positivo: autuar um contribuinte inocente)")
b[1] = trocar(b[1], "(Falso Negativo - deixar de autuar uma empresa fraudadora)", "(falso negativo: deixar de autuar uma empresa fraudadora)")
s9["tip"] = ["Regra Decisória do p-valor",
             "Valor-p menor ou igual ao nível de significância: rejeita-se H0. Valor-p maior: não se rejeita H0, o que não prova que H0 é verdadeira."]

# ------------------------------------------------------------ 15. tipos de variáveis e histograma
s15 = sec("15. Distribuições de Frequência")
s15["bullets"].insert(0, [
    "Tipos de Variáveis",
    "Qualitativas nominais (estado civil, região, sem ordem), qualitativas ordinais (grau de instrução, com ordem), quantitativas "
    "discretas (contagens, como número de filhos) e quantitativas contínuas (medidas, como salário e idade). Cobrado na questão 16 dos "
    "Conhecimentos Básicos do BNDES 2024 (gabarito: número de filhos é quantitativa discreta)."])
b = bul(s15, "Gráficos")
b[1] = b[1] + (" Para mostrar quantos contribuintes há em cada faixa salarial, o gráfico adequado é o histograma (CNU 2024, bloco 2, tarde, 43). "
               "Em tabelas, procure o valor que foge do padrão da série: na questão 11 dos Conhecimentos Básicos do BNDES 2024, a taxa de "
               "participação salta de cerca de 20 para 40,1 em 2012, um valor atípico (outlier).")

# ------------------------------------------------------------ 16. escolha da amostragem
s16 = sec("16. Amostragem")
s16["bullets"].append([
    "Qual Amostragem Escolher",
    "Para fazer inferência, a amostra precisa ser probabilística. Sem informação sobre a composição da população, não há como estratificar "
    "nem fixar cotas; se qualquer indivíduo pode ser sorteado, a aleatória simples é a escolha (CNU 2024, bloco 7, tarde, 28). Cotas, "
    "conveniência e bola de neve não são probabilísticas."])

# ------------------------------------------------------------ 17. estimadores e largura do IC
s17 = sec("17. Inferência em Detalhe")
s17["bullets"].append([
    "Propriedades de Estimadores",
    "Não tendencioso (não viesado): E(T) = parâmetro. Eficiente: menor variância entre os não tendenciosos. Consistente: converge para o "
    "parâmetro quando n cresce. Para T = (X1 + 2X2 + 3X3 + 4X4) / 10 com Xi normais independentes: E(T) = 10 mu / 10 = mu; Var(T) = (1 + 4 + "
    "9 + 16) sigma^2 / 100 = 0,3 sigma^2; T é normal (combinação linear de normais). A média simples das quatro observações, com variância "
    "0,25 sigma^2, é mais eficiente (CNU 2024, bloco 7, tarde, 21)."])
s17["bullets"].append([
    "Largura do Intervalo de Confiança",
    "Largura = 2 x z x sigma / raiz(n). Diminui com menor nível de confiança, menor desvio padrão ou amostra maior; a média amostral só "
    "desloca o centro do intervalo (CNU 2024, bloco 2, tarde, 48). Reduzir o nível de significância aumenta a confiança e alarga o intervalo."])

# ------------------------------------------------------------ 14. matemática financeira
s14 = sec("14. Matemática Financeira")
s14["bullets"].append([
    "Casos da Cesgranrio em Matemática Financeira",
    "Juros totais no SAC: os juros caem em progressão aritmética, então somam (primeiro + último) / 2 x n, como na questão 51 de Economia "
    "do BNDES 2024 ((144.000 + 2.400) / 2 x 60 = 4.392.000). Price com carência e juros pagos: o saldo não cresce, e a prestação é PMT = "
    "PV x i x (1 + i)^n / [(1 + i)^n - 1] (questão 50: 100 x 0,01 x 1,431 / 0,431 = 3,32 milhões). TIR de dois períodos: com x = 1 / (1 + i), "
    "a equação vira um polinômio do 2º grau (questão 49: cerca de 28%). Saldo devedor com pagamentos parciais: capitalize e abata mês a mês "
    "(questão 44 de Ciências Contábeis: cerca de 95 mil)."])

# ------------------------------------------------------------ 20. dica
s20 = sec("20. Aprofundamento")
s20["tip"][1] = s20["tip"][1].replace("NÃO significa", "não significa").replace("o MÉTODO de construção", "o método de construção")

# ------------------------------------------------------------ 21. Como a Cesgranrio cobra; 22. Referências
antiga = S.pop()
assert antiga["title"].startswith("21. Referências"), antiga["title"]
S.append({
    "title": "21. Como a Cesgranrio Cobra Estatística e Matemática Financeira",
    "content": "Base real: 16 questões no banco. Estatística (12): BNDES 2024, Conhecimentos Básicos 11 (valor atípico em tabela, E), 15 "
               "(coeficiente de variação, B) e 16 (tipos de variáveis, C); Economia 48 (probabilidades proporcionais, E); Ciência de Dados "
               "39 (Bayes, D), 40 (correlação, C) e 41 (quartis e CV, E); CNU 2024, tarde, bloco 2: 43 (histograma, A), 48 (largura do IC, D) "
               "e 49 (dispersão, D); bloco 7: 21 (estimador, E) e 28 (amostragem, B). As 8 últimas citadas de Ciência de Dados e do CNU "
               "formam o lote B9, importado nesta revisão. Matemática Financeira (4): BNDES 2024, Ciências Contábeis 44 (saldo devedor, A) "
               "e Economia 49 (TIR, D), 50 (Price, A) e 51 (juros do SAC, A).",
    "bullets": [
        ["1. Conceito Mais que Conta",
         "Metade das questões de Estatística não pede cálculo: tipo de variável, gráfico adequado, tipo de amostragem, correlação versus "
         "regressão, efeito de um erro de medida sobre a dispersão. Saber a definição resolve."],
        ["2. Contas Curtas com Dado Pronto",
         "Quando há cálculo, ele é curto: CV = desvio / média, Bayes com dois ramos, quartis em porcentagem, soma de pesos ao quadrado. "
         "Na Matemática Financeira, a banca fornece a potência (1,01^36 = 1,431) ou a tabela do financiamento."],
        ["3. Contexto do Cargo",
         "Os enunciados usam dados públicos e situações do órgão (Censo 2022, imposto de renda, avaliação de políticas públicas, "
         "financiamento do BNDES). Para a SEFAZ, espere arrecadação, fiscalização e amostragem de contribuintes."],
        ["4. Distratores Previsíveis",
         "As alternativas erradas trazem a confusão clássica: desvio padrão no lugar do CV, regressão no lugar de correlação, cotas no lugar "
         "de aleatória, nível de significância no lugar de nível de confiança, número próximo do certo por arredondamento."],
    ],
    "tip": ["Estratégia de Prova",
            "Antes de calcular, verifique se a pergunta é conceitual. Se for conta, escreva a fórmula e confira as unidades; nas "
            "alternativas numéricas, os valores errados costumam vir de um passo esquecido."],
})
bullets_antigos = {b[0]: b[1] for b in antiga["bullets"]}
S.append({
    "title": "22. Referências e Conferência",
    "content": "Conferência realizada em 21/09/2026, com aprofundamento em 22/09/2026 (seção 20). Revisão para o padrão Cesgranrio em "
               "03/12/2026 (seção 21 e acréscimos nas seções 4 a 6 e 14 a 17). Todos os exemplos numéricos foram recalculados.",
    "bullets": [
        ["Referências",
         bullets_antigos["Referências"] + " Gujarati, Econometria Básica (regressão e correlação). Cadernos e gabaritos oficiais do BNDES 2024 "
         "(Conhecimentos Básicos, Ciências Contábeis, Ciência de Dados e Economia) e do CNU 2024 (prova da tarde, blocos 2 e 7)."],
        ["Corrigido na revisão de 22/09/2026", bullets_antigos["Corrigido nesta revisão"]],
        ["Corrigido na revisão de 03/12/2026",
         "Distribuição t de Student restrita a amostras pequenas; mnemônico informal do p-valor; menção a duas bancas sem fonte; travessões "
         "intercalando explicações; exclamações e caixa alta em dicas."],
        ["A conferir", bullets_antigos["A conferir"]],
    ],
    "tip": antiga["tip"],
})

ap["subtitle"] = ap["subtitle"] + " e como a Cesgranrio cobra"

with open(ARQ, "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False, indent=2)
print(f"Apostila de Estatística e RLM atualizada: {len(S)} seções.")
