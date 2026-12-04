"""Fase E do PLANO_MODO_CESGRANRIO.md: apostila de Ciência de Dados e Big Data.

1. Correções da releitura de 02/12/2026: HBase descrito como "NoSQL colunar" (é de colunas largas);
   dicas que atribuíam pegadinhas à FGV sem evidência; faixa da AUC na seção 20 sem a ressalva de valores
   abaixo de 0,5; LGPD, art. 20, sem a informação de que a revisão por pessoa natural deixou de ser exigida.
2. Acréscimos guiados pelas questões reais da Cesgranrio no banco (BNDES 2024: básicas 19; Desenvolvimento 54
   e 60; discursivas de Ciência de Dados 3, 4 e 5): tarefas de cada fase do CRISP-DM, funções de ativação e
   gradiente que desaparece, K-NN resolvido, justiça e equidade (Gender Shades), lógica fuzzy e a seção
   "Como a Cesgranrio cobra".
Idempotente. Relatório: dados/auditoria_apostilas/31_ciencia_dados_cesgranrio.md
Uso (na pasta do app): python dados/auditoria_apostilas/aplicar_31_ciencia_dados_cesgranrio.py
"""
import json
import os
import shutil
import sys

APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARQ = os.path.join(APP, "apostilas_conteudo.json")
BACKUP = os.path.join(APP, "apostilas_conteudo.backup_20261202_antes_ciencia_dados.json")
dados = json.load(open(ARQ, encoding="utf-8"))
ap = next(a for a in dados if a["title"] == "Manual: Ciência de Dados e Big Data")
S = ap["sections"]

if any(s["title"].startswith("22. Como a Cesgranrio") for s in S):
    print("Apostila de Ciência de Dados já atualizada para a Cesgranrio; nada a fazer.")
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


# ------------------------------------------------------------ 1. CRISP-DM
s1 = sec("1. Fundamentos")
s1["bullets"].insert(1, [
    "Tarefas de Cada Fase (CRISP-DM 1.0)",
    "Entendimento do negócio: determinar os objetivos do negócio, avaliar a situação, definir as metas de mineração e elaborar o plano do projeto. "
    "Entendimento dos dados: coletar os dados iniciais, descrevê-los, explorá-los e verificar sua qualidade, sempre à luz dos objetivos do negócio. "
    "Preparação: selecionar, limpar, construir (novos atributos), integrar e formatar os dados. "
    "Modelagem: escolher as técnicas, definir o desenho de teste, construir e avaliar tecnicamente os modelos (inclui o ajuste de parâmetros). "
    "Avaliação: avaliar os resultados frente aos objetivos do negócio, revisar o processo e decidir os próximos passos. "
    "Implantação (deployment, traduzida na prova da Cesgranrio como 'Desenvolvimento'): planejar a implantação, o monitoramento e a manutenção, produzir o relatório final e revisar o projeto. "
    "Na questão 19 das básicas do BNDES 2024, limpeza e transformação (preparação), escolha de técnicas e ajuste de parâmetros (modelagem) eram os distratores da compreensão dos dados."])

# ------------------------------------------------------------ 3. Supervisionado
s3 = sec("3. Aprendizado de Máquina Supervisionado")
s3["tip"][0] = "Diferença Crítica: Ridge versus Lasso"
s3["tip"][1] = trocar(s3["tip"][1], "Lembre-se da pegadinha clássica da FGV: A regularização", "A regularização")
b = bul(s3, "K-Nearest Neighbors")
b[1] = b[1] + (" Passos: calcular a distância (em geral euclidiana) do ponto novo a todos os pontos conhecidos, tomar os k mais próximos e atribuir a classe majoritária; k ímpar evita empate entre duas classes, e as variáveis devem estar na mesma escala. "
               "Exemplo da discursiva 4 de Ciência de Dados do BNDES 2024, com k = 3: positivos (1,2), (4,4), (8,9), (9,7) e negativos (3,3), (5,5), (7,6), (6,8). "
               "Para (2,3), os três vizinhos são (3,3) negativo (d = 1), (1,2) positivo (d = 1,41) e (4,4) positivo (d = 2,24): classe positiva. "
               "Para (8,8): (8,9) positivo (d = 1), (9,7) positivo (d = 1,41) e (6,8) negativo (d = 2): classe positiva.")

# ------------------------------------------------------------ 6. AUC na seção 20
s20 = sec("20. Aprofundamento")
b = bul(s20, "Curva ROC e AUC")
b[1] = trocar(b[1], "em um único número entre 0,5 (modelo aleatório) e 1,0 (classificador perfeito),",
              "em um único número, em geral entre 0,5 (modelo aleatório) e 1,0 (classificador perfeito); abaixo de 0,5, o modelo é pior que o acaso,")

# ------------------------------------------------------------ 8. Spark
s8 = sec("8. Processamento Distribuído")
s8["tip"][0] = "Pegadinha Clássica de Spark: Execução Tardia"

# ------------------------------------------------------------ 12. Redes neurais
s12 = sec("12. Redes Neurais")
b = bul(s12, "Neurônio artificial e funções de ativação")
b[1] = b[1] + (" Gradiente que desaparece: a sigmoide e a tanh saturam (derivada perto de zero nos extremos; a da sigmoide nunca passa de 0,25), e o gradiente encolhe a cada camada na retropropagação. "
               "A ReLU tem derivada 1 para entradas positivas, por isso é preferida em redes profundas e mitiga o problema (BNDES 2024, Desenvolvimento, questão 60). "
               "Seu defeito é o neurônio que 'morre' (sempre zero), contornado pela Leaky ReLU, que deixa uma pequena inclinação para valores negativos.")
b = bul(s12, "Combate ao overfitting")
b[1] = b[1] + (" Redes neurais servem tanto para classificação quanto para regressão (saída linear com erro quadrático), redes mais profundas não convergem necessariamente mais rápido, e o dropout reduz, e não aumenta, o sobreajuste: eram os distratores da questão 60.")

# ------------------------------------------------------------ 16. Ética
s16 = sec("16. Ética")
b = bul(s16, "Viés algorítmico")
b[1] = b[1] + (" Justiça (fairness) é a ausência de tratamento discriminatório ou de desempenho sistematicamente pior para grupos; equidade é tratar de modo diferente quem está em situação diferente para chegar a resultados equivalentes, por exemplo corrigindo a sub-representação nos dados de treino. "
               "O estudo Gender Shades (Buolamwini e Gebru, 2018) mostrou erros de até 0,8% em homens de pele clara contra até 34% em mulheres negras em softwares comerciais de reconhecimento facial, caso usado na discursiva 3 de Ciência de Dados do BNDES 2024. "
               "Medidas típicas: avaliar o desempenho por grupo, balancear os dados, fixar limiares por grupo quando justificável, manter revisão humana e caminho alternativo de acesso.")
b = bul(s16, "LGPD e decisões automatizadas")
b[1] = b[1] + (" A redação original exigia revisão por pessoa natural; a Lei nº 13.853/2019 retirou essa exigência, e o texto vigente garante a revisão, sem dizer que deve ser humana. Se o controlador negar as informações alegando segredo comercial ou industrial, a ANPD pode fazer auditoria para verificar aspectos discriminatórios (art. 20, § 2º).")

# ------------------------------------------------------------ 18. Hadoop
s18 = sec("18. Hadoop e Spark")
b = bul(s18, "Ferramentas do ecossistema Hadoop")
b[1] = trocar(b[1], "HBase (banco NoSQL colunar sobre HDFS)", "HBase (banco NoSQL de colunas largas sobre o HDFS, para leitura e escrita por chave; não é banco colunar analítico)")

# ------------------------------------------------------------ novas seções antes das referências
ref = S.pop()
assert ref["title"].startswith("21. Referências")

S.append({
    "title": "21. Lógica Fuzzy e Sistemas de Inferência",
    "content": "A lógica fuzzy (difusa), proposta por Lotfi Zadeh em 1965, estende a lógica booleana: um elemento pertence a um conjunto com um grau entre 0 e 1, e não apenas 0 ou 1. Serve para modelar categorias de fronteira imprecisa, como 'temperatura alta' ou 'risco moderado' (BNDES 2024, Desenvolvimento, questão 54).",
    "bullets": [
        ["Conjuntos e Funções de Pertinência",
         "Conjunto clássico (crisp): pertinência 0 ou 1. Conjunto fuzzy: pertinência gradual, dada por uma função que pode ser triangular, trapezoidal, gaussiana ou sigmoide; não precisa ser linear. Variável linguística: assume termos como baixo, médio e alto, cada um com sua função."],
        ["Operadores",
         "No padrão de Zadeh: E (interseção) pelo mínimo das pertinências; OU (união) pelo máximo; NÃO (complemento) por 1 menos a pertinência. Outras normas (como o produto) também são usadas."],
        ["Sistema de Inferência Fuzzy",
         "Etapas: fuzzificação (converte a entrada numérica em graus de pertinência), base de regras 'se ... então' escritas por especialistas, inferência (Mamdani, com consequentes fuzzy; Takagi-Sugeno, com consequentes em função das entradas) e defuzzificação (converte o resultado em número, por exemplo pelo centroide). Uso clássico em controle (climatização, freios, eletrodomésticos)."],
    ],
    "tip": ["Fuzzy Não é Probabilidade",
            "Grau de pertinência mede o quanto algo se encaixa numa categoria vaga; probabilidade mede a chance de um evento incerto. Na questão 54, as alternativas erradas diziam 'limites bem definidos', 'sempre conjuntos crisp' e 'somente funções lineares'."],
})

S.append({
    "title": "22. Como a Cesgranrio Cobra Ciência de Dados e IA",
    "content": "O banco do simulado tem poucas questões objetivas da Cesgranrio deste tema: CRISP-DM (BNDES 2024, básicas, 19), lógica fuzzy (Desenvolvimento, 54) e redes neurais (Desenvolvimento, 60). A prova discursiva de Ciência de Dados do mesmo certame mostra o resto do padrão: governança de IA (questão 3), K-NN à mão (questão 4) e conversão de JSON para XML (questão 5), além de uma de análise de investimentos (questão 2).",
    "bullets": [
        ["1. Fase ou Tarefa Certa do Processo",
         "No CRISP-DM, a banca lista as fases e pergunta as tarefas de uma delas; as erradas são tarefas reais de outras fases. Decore as tarefas de cada fase (seção 1), não só os nomes."],
        ["2. Uma Afirmação Correta entre Quatro Absolutas",
         "Nas questões de redes neurais e de fuzzy, as erradas usam 'sempre', 'somente', 'não podem', 'exclusivamente', 'independente'. A certa é a que descreve uma propriedade técnica com moderação ('ajuda a mitigar', 'permite modelar')."],
        ["3. Discursiva com Cálculo à Mão",
         "A discursiva de K-NN pedia gráfico de dispersão e a classe de dois pontos com k = 3. Mostre as distâncias, ordene os vizinhos e conte os votos; a pontuação premia o caminho, não só a classe."],
        ["4. Discursiva Conceitual com Caso Real",
         "A de governança de IA partia do estudo Gender Shades e pedia os conceitos de justiça e equidade aplicados a um sistema de acesso por reconhecimento facial. Defina, aplique ao caso e proponha medidas (avaliação por grupo, dados balanceados, revisão humana, alternativa de acesso)."],
        ["5. Formatos de Dados",
         "Na conversão de JSON para XML, cada chave vira elemento, objetos aninhados viram elementos aninhados, o XML precisa de um único elemento raiz e os valores viram conteúdo de texto (ou atributos, se o enunciado permitir). Declaração <?xml version=\"1.0\" encoding=\"UTF-8\"?> no início."],
    ],
    "tip": ["Estratégia de Prova",
            "Treine o K-NN e o K-Means à mão com poucos pontos, as tarefas das seis fases do CRISP-DM e as funções de ativação com suas derivadas. Na discursiva, defina antes de aplicar."],
})

ref["title"] = "23. Referências e Conferência"
ref["content"] = "Conferência realizada em 21/09/2026 e revisão para o padrão Cesgranrio em 02/12/2026 (seções 21 e 22 e ajustes nas anteriores)."
b = bul(ref, "Referências")
b[1] = b[1] + (" Revisão de 02/12/2026: Chapman et al., CRISP-DM 1.0 Step-by-step data mining guide (2000); Zadeh, Fuzzy Sets (1965); Buolamwini e Gebru, Gender Shades (2018); Lei nº 13.853/2019 (nova redação do art. 20 da LGPD).")
ref["bullets"].append(
    ["Corrigido na revisão de 02/12/2026",
     "HBase é de colunas largas, não colunar analítico; dicas sem atribuição à FGV; AUC abaixo de 0,5; revisão de decisão automatizada sem exigência de pessoa natural (Lei 13.853/2019)."])
S.append(ref)

ap["subtitle"] = ("CRISP-DM, Machine Learning, Ensembles, Agrupamento, Avaliação, Deep Learning, IA Generativa e LLMs, Agentes, MLOps, "
                  "Ética e Governança de IA, Lógica Fuzzy, Hadoop, Spark, PLN, Python e como a Cesgranrio cobra")

json.dump(dados, open(ARQ, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(f"Apostila de Ciência de Dados atualizada: {len(S)} seções.")
