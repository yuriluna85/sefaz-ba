"""Fase B, lote B3: Matemática Financeira, Estatística, Economia e Políticas Públicas (Cesgranrio, BNDES 2024).

Fonte: BNDES, Seleção Pública Edital nº 01/2024 (Fundação Cesgranrio), prova objetiva da manhã de
13/10/2024: Conhecimentos Transversais (questões 7, 11 e 17, comuns a todos os perfis) e Analista /
Economia, Prova 11 (questões 36, 37, 38, 43, 44, 48 a 54, 58 e 64). Caderno e "Gabarito Final, após
avaliação dos recursos" baixados da página oficial do BNDES em 01/12/2026.

Ficaram de fora da Prova 11: 45 (dados em painel: pelo critério de Gujarati, as alternativas A e E também
são verdadeiras, sem justificativa honesta para o gabarito único) e 47 (econometria de séries além do
escopo); 39 a 42, 46, 55 a 57, 59 a 63 e 65 a 70 (organização industrial, desenvolvimento, história
econômica, comércio exterior, Basileia e fundos do BNDES, fora do programa provável da SEFAZ-BA).
Das Transversais, ficaram de fora as de meio ambiente, produtos do BNDES e Censo, e a 10 (depende de gráfico).

Uso: python importar_cesgranrio_lote_b3_economia_quant.py   (idempotente)
"""
import json
import os
import shutil
import sys
from datetime import date

BASE = os.path.dirname(os.path.abspath(__file__))
ARQ = os.path.join(BASE, "questions.json")
PREFIXO = "cesg_b3_bndes2024_"
URL_PAGINA = "https://www.bndes.gov.br/wps/portal/site/home/quem-somos/trabalhar-no-bndes/concursos-selecao-publica-2024"

ECONOMIA = dict(subject="Economia", category="general", cargos=["auditor_ti"], escopo="correlato")
ECON_PUBLICA = dict(subject="Economia do Setor Público", category="general", cargos=["auditor_ti"], escopo="correlato")
MATFIN = dict(subject="Matemática Financeira", category="general", cargos=["auditor_ti", "agente"], escopo="correlato")
ESTATISTICA = dict(subject="Estatística", category="general", cargos=["auditor_ti", "agente"], escopo="edital_ba_2022")
ADM_PUBLICA = dict(subject="Administração Pública", category="ti", cargos=["auditor_ti"], escopo="correlato")

PROVAS = {"basicos": "Conhecimentos Básicos (comuns a todos os perfis de Analista)",
          "economia": "Analista / Economia (Prova 11)"}


def q(prova, numero, perfil, topic, question, options, correct, explanation, option_explanations, fundamento):
    item = {
        "id": f"{PREFIXO}{prova}_{numero}",
        "topic": topic,
        "source": f"Cesgranrio - BNDES (2024) - {PROVAS[prova]}, questão {numero}",
        "question": question,
        "options": options,
        "correct": correct,
        "explanation": explanation,
        "option_explanations": option_explanations,
        "fundamento": fundamento,
        "banca": "CESGRANRIO",
        "certame": "BNDES 2024",
        "nivel": "superior",
        "gabarito_oficial_conferido": True,
        "gabarito_status": "definitivo",
        "origem": URL_PAGINA,
        "lote": "B3",
    }
    item.update(perfil)
    return item


QUESTOES = [
    # ------------------------------------------------------------------ Conhecimentos Transversais
    q("basicos", 7, ADM_PUBLICA, "Ciclo de políticas públicas: fase de implementação",
      "O processo de elaboração de políticas públicas é conhecido como \"ciclo de políticas públicas\". Esse ciclo organiza a vida de uma política pública em fases sequenciais e interdependentes.\n\nÉ na fase de implementação de uma política pública que ocorre a",
      {"A": "elaboração de propostas para a resolução de um problema.",
       "B": "formulação de diferentes alternativas para soluções de problemas.",
       "C": "priorização de um problema, com base em sua importância e na capacidade do governo de atuar sobre ele.",
       "D": "utilização de indicadores para monitoramento da política pública.",
       "E": "utilização de instrumentos, como a regulamentação, a desregulamentação e a legalização."},
      "E",
      "Na implementação, a decisão vira ação: o governo mobiliza os instrumentos de política pública (regulamentação, desregulamentação, legalização, incentivos, prestação direta). As outras alternativas descrevem formação da agenda, formulação de alternativas e avaliação.",
      {"A": "Elaborar propostas para resolver o problema é próprio da formulação de alternativas.",
       "B": "Formular alternativas de solução também é fase anterior à tomada de decisão e à implementação.",
       "C": "Priorizar problemas é a formação da agenda.",
       "D": "O uso de indicadores para acompanhar resultados caracteriza o monitoramento e a avaliação.",
       "E": "Correta. Implementar é aplicar os instrumentos escolhidos, como regulamentar, desregulamentar ou legalizar."},
      "Ciclo de políticas públicas: agenda, formulação, decisão, implementação e avaliação"),

    q("basicos", 11, ESTATISTICA, "Leitura de tabela e identificação de valor atípico (outlier)",
      "Considere as informações da Tabela a seguir sobre a taxa de desemprego de mulheres, a taxa de participação de mulheres no mercado de trabalho e a razão entre o salário médio feminino e o masculino.\n\nVariável (2003; 2004; 2005; 2006; 2007; 2008; 2009; 2011; 2012)\nTaxa de desemprego (em p.p.): 4,5; 4,9; 5,1; 4,6; 4,7; 4,4; 4,9; 4,2; 3,6\nTaxa de participação (em p.p.): 22,2; 21,6; 20,7; 20,3; 20,1; 20,2; 19,6; 20,7; 40,1\nRazão entre o salário médio feminino e o masculino: 0,63; 0,63; 0,64; 0,65; 0,66; 0,66; 0,67; 0,7; 0,7\n\n(O caderno original não traz a coluna de 2010.)\n\nDe acordo com a leitura dos dados da Tabela, é possível concluir que:",
      {"A": "o salário dos homens aumentou, em relação ao salário das mulheres, entre 2003 e 2012.",
       "B": "o salário dos homens em 2012 representa 70% do salário das mulheres.",
       "C": "o salário dos homens aumentou, em relação ao salário das mulheres, entre 2004 e 2007.",
       "D": "a taxa de participação das mulheres no mercado de trabalho aumentou entre 2003 e 2009.",
       "E": "a taxa de participação das mulheres no mercado de trabalho, no ano de 2012, pode ser considerada um outlier."},
      "E",
      "A taxa de participação oscila entre 19,6 e 22,2 de 2003 a 2011 e salta para 40,1 em 2012, quase o dobro do padrão da série: é um valor atípico (outlier).",
      {"A": "A razão feminino/masculino subiu de 0,63 para 0,70: o salário das mulheres cresceu em relação ao dos homens, não o contrário.",
       "B": "A razão é feminino sobre masculino: em 2012, o salário das mulheres é 70% do dos homens, e não o inverso.",
       "C": "Entre 2004 e 2007 a razão foi de 0,63 para 0,66; de novo, o salário feminino ganhou terreno.",
       "D": "A participação caiu de 22,2 (2003) para 19,6 (2009).",
       "E": "Correta. 40,1 destoa fortemente dos demais valores (19,6 a 22,2): é outlier."},
      "Estatística descritiva: leitura de tabelas, razões e valores atípicos"),

    q("basicos", 17, ADM_PUBLICA, "Avaliação de políticas públicas: efetividade",
      "A avaliação de uma política pública é o processo de julgamento sobre o sucesso ou a falha de projetos que foram colocados em prática.\n\nNesse processo, o critério de avaliação de políticas públicas que corresponde aos resultados sociais obtidos com a redução do problema e com a melhoria do bem-estar da população é o critério de",
      {"A": "economicidade", "B": "eficiência administrativa", "C": "equidade", "D": "efetividade", "E": "igualdade"},
      "D",
      "Efetividade mede o impacto: em que grau a política alterou a realidade, reduzindo o problema e melhorando o bem-estar da população.",
      {"A": "Economicidade mede o custo dos insumos (obter recursos ao menor custo), não os resultados sociais.",
       "B": "Eficiência relaciona produtos e recursos usados; não mede o impacto na sociedade.",
       "C": "Equidade avalia a distribuição justa dos benefícios entre grupos, não o impacto geral sobre o problema.",
       "D": "Correta. Efetividade é o impacto: redução do problema e melhoria do bem-estar.",
       "E": "Igualdade trata de tratamento uniforme, não da medida de resultados sociais."},
      "Critérios de avaliação de políticas públicas: economicidade, eficiência, eficácia, efetividade e equidade"),

    # ------------------------------------------------------------------ Economia: microeconomia
    q("economia", 36, ECONOMIA, "Rendimentos marginais decrescentes e custos de curto prazo",
      "A Lei dos Rendimentos Marginais Decrescentes descreve uma característica comum a muitos processos de produção, segundo a qual, sendo fixos os demais fatores de produção, a partir de certa quantidade, quanto mais se utiliza de um fator de produção variável, menor será o produto marginal desse fator.\n\nCom isso, o produto médio do fator de produção variável torna-se decrescente, ocasionando assim a(o)",
      {"A": "redução do custo variável médio", "B": "redução do custo marginal", "C": "redução do custo fixo médio",
       "D": "aumento do custo variável médio", "E": "aumento do custo fixo médio"},
      "D",
      "Com um só fator variável, o custo variável médio é o preço do fator dividido pelo produto médio (CVMe = w / PMe). Se o produto médio cai, o custo variável médio sobe. Pelo mesmo raciocínio, o custo marginal (w / PMg) também sobe quando o produto marginal cai.",
      {"A": "Com produto médio decrescente, o custo variável médio aumenta, não diminui.",
       "B": "Produto marginal decrescente eleva o custo marginal (CMg = w / PMg).",
       "C": "O custo fixo médio cai sempre que a produção aumenta, mas isso não decorre do produto médio do fator variável.",
       "D": "Correta. CVMe = w / PMe: queda do produto médio implica alta do custo variável médio.",
       "E": "O custo fixo médio (CF / q) diminui com o aumento da produção; não aumenta."},
      "Teoria da produção e dos custos: CVMe = w / PMe e CMg = w / PMg"),

    q("economia", 37, ECONOMIA, "Teoria dos custos de transação: mercado versus hierarquia",
      "De acordo com a teoria dos custos de transação, as transações mediadas pelo mercado são mais vantajosas do que a integração de transações na estrutura hierarquizada da empresa (verticalização) quando há",
      {"A": "comportamentos oportunistas e manipulação das assimetrias de informação por parte dos agentes no mercado.",
       "B": "racionalidade limitada dos agentes do mercado em condições de complexidade e incerteza.",
       "C": "transações em pequeno número envolvendo ativos específicos no mercado.",
       "D": "poucos vendedores e poucos compradores no mercado, em relação quase exclusiva.",
       "E": "economias de escala do mercado, com grande número de transações e ativos de baixa especificidade."},
      "E",
      "Na teoria dos custos de transação, o mercado é a forma de governança mais eficiente quando os ativos têm baixa especificidade e há muitas transações e muitos fornecedores: a concorrência disciplina o oportunismo e o fornecedor externo aproveita economias de escala. Oportunismo, racionalidade limitada, ativos específicos e relação de pequenos números favorecem a integração vertical.",
      {"A": "Oportunismo e manipulação de assimetrias elevam os custos de transação no mercado e favorecem a integração.",
       "B": "Racionalidade limitada sob complexidade e incerteza dificulta contratos completos e favorece a hierarquia.",
       "C": "Ativos específicos em transações de pequenos números criam dependência bilateral e risco de oportunismo: favorecem a verticalização.",
       "D": "Relação quase exclusiva entre poucas partes é o problema dos pequenos números, que também favorece a integração.",
       "E": "Correta. Ativos pouco específicos, muitas transações e economias de escala do fornecedor tornam o mercado mais vantajoso."},
      "Teoria dos custos de transação (Coase, Williamson): especificidade de ativos, oportunismo e racionalidade limitada"),

    q("economia", 38, ECONOMIA, "Relação principal-agente: seleção adversa",
      "A teoria do principal-agente aborda uma relação em que uma das partes (o principal) contrata a outra (o agente) para desempenhar alguma atividade em seu nome. Essa situação traz a possibilidade de que haja conflitos de interesses entre as partes envolvidas, os quais podem agravar-se diante de diversos problemas.\n\nUm desses problemas é a seleção adversa, que se caracteriza pela existência de",
      {"A": "assimetria de informações entre o agente e o principal.",
       "B": "discriminação por parte do principal na contratação do agente.",
       "C": "condutas oportunistas do agente omitidas na contratação.",
       "D": "decisões equivocadas do agente na execução da atividade contratada.",
       "E": "comportamentos do agente que não são observáveis pelo principal."},
      "A",
      "Seleção adversa é problema de informação oculta antes do contrato: o agente conhece características suas (qualidade, risco) que o principal não observa. Comportamentos não observáveis depois do contrato caracterizam o risco moral.",
      {"A": "Correta. A seleção adversa nasce da assimetria de informações sobre características do agente na contratação.",
       "B": "Discriminação do principal não é o conceito; o problema está na informação de que o principal não dispõe.",
       "C": "Condutas (ações) oportunistas dizem respeito ao comportamento do agente, tema do risco moral; a seleção adversa refere-se a características ocultas.",
       "D": "Decisões equivocadas na execução não caracterizam problema de informação pré-contratual.",
       "E": "Comportamentos não observáveis pelo principal, depois de firmado o contrato, definem o risco moral (ação oculta)."},
      "Assimetria de informação: seleção adversa (informação oculta) e risco moral (ação oculta)"),

    # ------------------------------------------------------------------ Economia do setor público
    q("economia", 43, ECON_PUBLICA, "Resultado primário, juros nominais e NFSP",
      "Considere a seguinte Tabela, que resume as informações sobre o Resultado Primário, os Juros Nominais e a Necessidade de Financiamento do Setor Público (NFSP), em percentual do PIB, obtidas no site do Banco Central do Brasil, entre os anos de 2010 e 2015:\n\n(2010; 2011; 2012; 2013; 2014; 2015)\nResultado Primário: 2,62; 2,94; 2,18; 1,72; -0,57; -1,88\nJuros Nominais: 5,03; 5,41; 4,45; 4,68; 5,58; 8,50\nNFSP: 2,41; 2,47; 2,27; 2,96; 6,05; 10,38\n\nDe acordo com as informações da Tabela, é possível inferir que",
      {"A": "houve queda na arrecadação do governo em 2015.",
       "B": "a diferença entre receitas e despesas do governo, em 2010, foi negativa.",
       "C": "a NFSP, em 2010, foi de 2,41% do PIB, resultado equivalente ao déficit primário do governo.",
       "D": "as receitas do governo, em 2013, foram maiores do que as despesas, mas, devido ao pagamento de juros, a NFSP aumentou.",
       "E": "as receitas do governo, em 2015, foram maiores do que as despesas, o que, descontado o pagamento de juros, aumentou a NFSP."},
      "D",
      "NFSP nominal = juros nominais - resultado primário. Em 2013: 4,68 - 1,72 = 2,96. O primário foi positivo (receitas primárias acima das despesas primárias), mas os juros superaram o superávit, e a NFSP subiu de 2,27 (2012) para 2,96.",
      {"A": "A tabela mostra resultados, não arrecadação; déficit primário pode vir de aumento de despesas, sem queda de receita.",
       "B": "Em 2010 o resultado primário foi positivo (2,62% do PIB).",
       "C": "Em 2010 houve superávit primário de 2,62; a NFSP de 2,41 é o déficit nominal (5,03 - 2,62), não o primário.",
       "D": "Correta. Superávit primário de 1,72, insuficiente para cobrir juros de 4,68: NFSP de 2,96, acima da de 2012.",
       "E": "Em 2015 o primário foi negativo (-1,88): as despesas primárias superaram as receitas."},
      "Conceitos fiscais do Banco Central: resultado primário, juros nominais e NFSP (resultado nominal)"),

    q("economia", 44, ECON_PUBLICA, "Princípios de um sistema tributário ideal",
      "Para poder cumprir suas funções principais, o governo precisa gerar recursos, sendo a arrecadação tributária uma das principais fontes de receita do governo.\n\nNo entanto, um sistema tributário \"ideal\" precisa considerar o princípio da",
      {"A": "equidade, segundo o qual a distribuição do bônus tributário deve ser equitativa entre os diversos indivíduos de uma sociedade.",
       "B": "regressividade, segundo o qual se deve tributar mais quem tem uma renda mais alta.",
       "C": "neutralidade, segundo o qual a cobrança de impostos deve ser tal que maximize os possíveis impactos positivos da tributação sobre a eficiência econômica.",
       "D": "simplicidade, segundo o qual o sistema tributário deve ser de fácil compreensão para o contribuinte e de fácil arrecadação para o governo.",
       "E": "progressividade, segundo o qual se devem elevar as fontes de arrecadação para o governo."},
      "D",
      "Os princípios clássicos de um bom sistema tributário são equidade, neutralidade, simplicidade, progressividade e flexibilidade. Só a alternativa D define corretamente o seu princípio: simplicidade é facilidade de compreensão para o contribuinte e de arrecadação para o governo.",
      {"A": "A equidade trata da distribuição justa do ônus tributário, não de um \"bônus\".",
       "B": "Tributar mais quem ganha mais define a progressividade; regressividade é o oposto e não é princípio desejável.",
       "C": "Neutralidade significa minimizar as distorções que o tributo causa nas decisões dos agentes, não maximizar impactos sobre a eficiência.",
       "D": "Correta. Simplicidade: fácil compreensão e baixo custo de cumprimento e de arrecadação.",
       "E": "Progressividade é a alíquota crescer com a base (renda), não elevar as fontes de arrecadação."},
      "Teoria da tributação: equidade, neutralidade, simplicidade e progressividade"),

    q("economia", 64, ECON_PUBLICA, "Reforma Tributária (EC nº 132/2023): distorções do sistema anterior",
      "Desde a redemocratização e a promulgação da Constituição de 1988, as diversas tentativas de promover uma Reforma Tributária no Brasil malograram, por falta de consenso político entre os atores envolvidos (Governos, Congresso, grupos de interesse, etc.). Finalmente, no ano passado, após ampla discussão e aprovação, pelo Congresso Nacional, promulgou-se a Emenda Constitucional nº 132, de 20 de dezembro de 2023, contendo o texto-base da Reforma Tributária no Brasil. A implementação dessa reforma, no entanto, não será imediata, pois dependerá da regulamentação do novo sistema de impostos.\n\nUm dos propósitos da Reforma Tributária recém-aprovada é corrigir as distorções do atual sistema de tributação brasileiro, que é caracterizado por",
      {"A": "mecanismos de arrecadação e compartilhamento dos impostos, pelas entidades subnacionais (estados e municípios), baseados no destino em que os bens e serviços são consumidos, e não na origem em que os mesmos são produzidos.",
       "B": "baixa regressividade e maior concentração em impostos diretos, abrangendo muitas faixas de renda sobre as quais incide a tributação.",
       "C": "baixa regressividade e elevada concentração em impostos indiretos, cuja incidência recai, de forma não cumulativa, sobre a demanda final.",
       "D": "elevada regressividade e maior concentração em impostos indiretos, que incidem, de forma cumulativa e não cumulativa, em cadeias produtivas, investimentos e exportações, acarretando multiplicação de incidência tributária e ineficiência produtiva.",
       "E": "elevado grau de informação, aos contribuintes, sobre o montante de tributos pagos no momento em que os bens e serviços são consumidos."},
      "D",
      "O sistema anterior concentra a carga em tributos sobre o consumo, o que o torna regressivo, e mistura incidência cumulativa e não cumulativa (PIS/Cofins, ICMS, IPI, ISS), com resíduos sobre investimento e exportação. A EC 132/2023 cria IBS e CBS não cumulativos, com cobrança no destino.",
      {"A": "É o contrário: o ICMS é, em regra, apropriado na origem, e a reforma desloca a arrecadação para o destino.",
       "B": "O sistema brasileiro é regressivo e concentrado em tributos indiretos, não diretos.",
       "C": "A regressividade é elevada, e há cumulatividade relevante; a não cumulatividade plena é objetivo da reforma.",
       "D": "Correta. Regressividade, peso dos tributos indiretos e cumulatividade em cadeias, investimentos e exportações.",
       "E": "O sistema anterior tem baixa transparência sobre o tributo embutido no preço; a reforma busca aumentá-la."},
      "EC nº 132/2023 (IBS, CBS, princípio do destino e não cumulatividade); diagnóstico do sistema tributário sobre o consumo"),

    # ------------------------------------------------------------------ Probabilidade e matemática financeira
    q("economia", 48, ESTATISTICA, "Probabilidade: eventos mutuamente exclusivos",
      "Suponha que as empresas Y, W e Z disputem a obtenção do contrato de prestação de um determinado serviço. A empresa Y estima que ela tenha probabilidade igual à da empresa W de obter o contrato, mas que, por sua vez, é igual a duas vezes a probabilidade de Z obter o mesmo contrato.\n\nSendo assim, a probabilidade de que as empresas Y ou Z obtenham o contrato é de",
      {"A": "20%", "B": "30%", "C": "40%", "D": "50%", "E": "60%"},
      "E",
      "Seja P(Z) = p. Então P(Y) = P(W) = 2p. Como só uma empresa ganha, 2p + 2p + p = 1, logo p = 0,2. P(Y ou Z) = 0,4 + 0,2 = 0,6 = 60%.",
      {"A": "20% é só a probabilidade de Z.",
       "B": "30% não resulta da soma de probabilidades dos eventos.",
       "C": "40% é só a probabilidade de Y (ou de W).",
       "D": "50% ignoraria a proporção 2 : 2 : 1 entre as empresas.",
       "E": "Correta. P(Y) + P(Z) = 0,4 + 0,2 = 0,6, pois os eventos são mutuamente exclusivos."},
      "Probabilidade: espaço amostral, eventos mutuamente exclusivos e regra da soma"),

    q("economia", 49, MATFIN, "Taxa interna de retorno (TIR)",
      "Um projeto, com vida útil de dois anos, prevê um investimento inicial de R$ 20 milhões no ano zero e tem prognósticos simplificados de lucro (fluxos de caixa do projeto) de R$ 10 milhões no ano 1 e de R$ 20 milhões no ano 2.\n\nA aproximação menos distante da Taxa Interna de Retorno (TIR) anual desse projeto é de",
      {"A": "25%", "B": "26%", "C": "27%", "D": "28%", "E": "29%"},
      "D",
      "A TIR zera o valor presente: -20 + 10 / (1 + i) + 20 / (1 + i)^2 = 0. Com x = 1 / (1 + i): 20x^2 + 10x - 20 = 0, ou 2x^2 + x - 2 = 0. x = (-1 + raiz de 17) / 4 = 0,7808. 1 + i = 1,2808, logo i é aproximadamente 28,08%.",
      {"A": "A 25%, o VPL é positivo (-20 + 8 + 12,8 = 0,8): a TIR é maior.",
       "B": "A 26%, o VPL ainda é positivo (cerca de 0,53).",
       "C": "A 27%, o VPL ainda é positivo (cerca de 0,27).",
       "D": "Correta. A raiz da equação dá TIR de aproximadamente 28,08%.",
       "E": "A 29%, o VPL já é negativo (cerca de -0,23); 28% é a mais próxima."},
      "TIR: taxa que iguala a zero o valor presente líquido do fluxo de caixa"),

    q("economia", 50, MATFIN, "Sistema francês (Price) com carência e juros pagos",
      "Uma empresa se credenciou em um banco para tomar empréstimo em uma linha de crédito ASG, visando a ampliar o uso de energia limpa em suas instalações. A empresa contratou um empréstimo no valor de R$ 100 milhões, a uma taxa de juro de 1% a.m. no sistema francês de amortização, com um período de carência de 6 meses (a primeira prestação será paga somente seis meses após a assinatura do contrato), e pagamento em 36 prestações mensais e iguais. Sabe-se que, para esse tipo de contrato, o tomador do empréstimo pagará, no período de carência, somente os juros. Sabe-se, ainda, que a data do empréstimo foi em dez/2023 e que a primeira prestação foi paga exatamente 6 meses depois, em jun/2024. A última prestação está prevista para mai/2027.\n\nConsiderando-se apenas essas informações e que, no período de carência, a empresa pagou mensalmente os juros cobrados, o valor mais próximo da segunda prestação, em milhões de reais, é\n\nDado: 1,01^36 = 1,431",
      {"A": "3,32", "B": "3,38", "C": "3,49", "D": "3,52", "E": "3,68"},
      "A",
      "Como os juros da carência foram pagos mês a mês, o saldo continua em R$ 100 milhões. No sistema francês, as 36 prestações são iguais: PMT = 100 x 0,01 x 1,431 / (1,431 - 1) = 1,431 / 0,431 = 3,32. A segunda prestação é igual à primeira.",
      {"A": "Correta. PMT = 100 x 0,01 x 1,431 / 0,431 = 3,32; no Price, todas as prestações são iguais.",
       "B": "Não corresponde ao cálculo da prestação sobre o saldo de 100.",
       "C": "Equivale a capitalizar cinco meses de juros no saldo (100 x 1,01^5), o que não ocorre: os juros da carência foram pagos.",
       "D": "Equivale a capitalizar os seis meses de carência (100 x 1,01^6 = 106,15), erro de quem ignora que os juros foram pagos.",
       "E": "Não corresponde ao sistema francês com saldo de 100 e 36 parcelas a 1% ao mês."},
      "Sistema francês (Price): PMT = PV x i x (1 + i)^n / [(1 + i)^n - 1]; carência com pagamento de juros mantém o saldo"),

    q("economia", 51, MATFIN, "Sistema de Amortização Constante (SAC): total de juros",
      "Uma certa empresa deseja modernizar sua frota de caminhões, visando a reduzir as emissões de gases do efeito estufa. Para isso, ela conseguiu uma linha de crédito ASG, no valor de R$ 7,2 milhões, por meio de um financiamento, em 60 meses, a uma taxa de juro de 2% ao mês, no Sistema de Amortização Constante (SAC).\n\nA planilha de amortização desse financiamento, em reais, está parcialmente representada no quadro a seguir.\n\nMês; Prestação; Amortização; Juros; Saldo Devedor\n0; 0,00; 0,00; 0,00; 7.200.000,00\n1; 264.000,00; 120.000,00; 144.000,00; 7.080.000,00\n2; 261.600,00; 120.000,00; 141.600,00; 6.960.000,00\n3; 259.200,00; 120.000,00; 139.200,00; 6.840.000,00\n4; 256.800,00; 120.000,00; 136.800,00; 6.720.000,00\n...\n60; 122.400,00; 120.000,00; 2.400,00; 0,00\n\nConsiderando-se que todas as prestações sejam pagas em dia e que não haja quaisquer descontos (ou taxas) adicionais nesse período, além dos juros do financiamento, o total de juros a serem pagos por essa empresa, em reais, será de",
      {"A": "4.392.000,00", "B": "4.568.000,00", "C": "4.662.000,00", "D": "4.764.000,00", "E": "4.832.000,00"},
      "A",
      "No SAC, os juros caem em progressão aritmética (de 144.000 no mês 1 a 2.400 no mês 60, razão -2.400). Soma = (144.000 + 2.400) / 2 x 60 = 73.200 x 60 = 4.392.000.",
      {"A": "Correta. Soma da PA dos juros: (144.000 + 2.400) x 60 / 2 = 4.392.000.",
       "B": "Fica acima da soma correta da progressão aritmética dos juros.",
       "C": "Fica acima da soma correta; os juros do SAC caem 2.400 por mês.",
       "D": "Não corresponde à soma da PA de 60 termos entre 144.000 e 2.400.",
       "E": "Não corresponde à soma da PA de 60 termos entre 144.000 e 2.400."},
      "SAC: amortização constante, juros decrescentes em progressão aritmética"),

    # ------------------------------------------------------------------ Macroeconomia
    q("economia", 52, ECONOMIA, "Contas nacionais: poupança nacional bruta",
      "De acordo com o Instituto Brasileiro de Geografia e Estatística (IBGE), as Contas Nacionais apresentaram os seguintes resultados no 4º Trimestre de 2023 (expressos em R$ milhões, aproximados, a preços correntes):\n\nProduto Interno Bruto (PIB): 2.831.341\nSalários líquidos recebidos do exterior: 600\nRendas de propriedades líquidas, recebidas do exterior: -86.671\nOutras transferências correntes líquidas, recebidas do exterior: 30\nDespesas de consumo final: 2.403.969\n\nDe acordo com os dados do IBGE, no 4º Trimestre de 2023, o valor da poupança nacional bruta brasileira, em R$ milhões, a preços correntes, foi de",
      {"A": "341.301", "B": "341.331", "C": "427.372", "D": "427.972", "E": "2.830.741"},
      "B",
      "Renda nacional disponível bruta = PIB + salários líquidos + rendas de propriedade líquidas + transferências correntes líquidas = 2.831.341 + 600 - 86.671 + 30 = 2.745.300. Poupança nacional bruta = renda disponível - consumo final = 2.745.300 - 2.403.969 = 341.331.",
      {"A": "Esquece as transferências correntes líquidas (30): 341.301.",
       "B": "Correta. 2.745.300 - 2.403.969 = 341.331.",
       "C": "PIB - consumo final = 427.372 é a poupança interna, que ignora as rendas e transferências com o exterior.",
       "D": "Soma só os salários do exterior ao PIB e esquece rendas de propriedade e transferências.",
       "E": "Não desconta o consumo final, que é o que separa renda de poupança."},
      "Contas nacionais: RNDB = PIB + rendas e transferências líquidas do exterior; poupança bruta = RNDB - consumo final"),

    q("economia", 53, ECONOMIA, "Escolas macroeconômicas: clássicos, Keynes, ciclos reais e Minsky",
      "No que diz respeito à determinação do produto real e do volume de emprego e aos fatores explicativos das flutuações cíclicas observadas nas economias capitalistas, considere as afirmativas abaixo.\n\nI - De acordo com o modelo clássico, a aceitação da lei de Say e da Teoria Quantitativa da Moeda, de um lado, e a hipótese de rigidez de preços e salários nominais, de outro, levam à conclusão de que as situações de equilíbrio entre oferta e demanda agregadas convergem para o pleno-emprego e para a ausência de qualquer tipo de desemprego voluntário ou involuntário.\nII - De acordo com o modelo keynesiano, só é possível haver equilíbrio entre oferta e demanda agregadas nas situações em que a economia funcione sob condições de plena capacidade e de pleno-emprego dos fatores produtivos.\nIII - De acordo com o modelo novo-clássico, de ciclos econômicos reais, o conjunto de propriedades macroeconômicas microfundamentadas e a incorporação de pressupostos, tais como a existência de um agente representativo que maximiza utilidades intertemporais, concorrência perfeita em todos os mercados, expectativas racionais, completa flexibilidade de preços e salários e a introdução de choques tecnológicos aleatórios, fazem com que as flutuações cíclicas sejam decorrentes de choques reais do lado da oferta, cujos efeitos se propagam até que a economia retorne a novo estado de equilíbrio.\nIV - De acordo com o modelo pós-keynesiano, na abordagem de Hyman Minsky, as flutuações cíclicas observadas refletem fases transitórias de instabilidade, causada pela excessiva desregulação dos mercados financeiros, já que, para o autor, o capitalismo é um sistema caracterizado pela tendência à estabilidade no longo prazo.\n\nEstá correto APENAS o que se afirma em",
      {"A": "III", "B": "IV", "C": "II e III", "D": "I, II e IV", "E": "II, III e IV"},
      "A",
      "Só III está correta: o modelo de ciclos reais explica as flutuações por choques tecnológicos de oferta em economia com preços flexíveis e expectativas racionais. I erra ao atribuir aos clássicos rigidez de preços e salários (eles supõem flexibilidade) e ao negar o desemprego voluntário. II erra porque, para Keynes, pode haver equilíbrio com desemprego involuntário. IV erra porque, para Minsky, o capitalismo é intrinsecamente instável.",
      {"A": "Correta. Apenas III descreve corretamente seu modelo.",
       "B": "IV é falsa: Minsky sustenta a hipótese da instabilidade financeira, inerente ao capitalismo, e não uma tendência à estabilidade.",
       "C": "II é falsa: o equilíbrio keynesiano pode ocorrer abaixo do pleno emprego.",
       "D": "I, II e IV são falsas.",
       "E": "II e IV são falsas."},
      "Teoria macroeconômica: modelo clássico, Keynes, novos-clássicos (ciclos reais) e Minsky"),

    q("economia", 54, ECONOMIA, "Política monetária: regra de Taylor",
      "Nas últimas décadas, a maioria dos Bancos Centrais abandonou a execução da política monetária de forma discricionária e passou a manejá-la através de regras estritas de fixação da taxa de juros nominal básica de curto prazo (denominada policy rate). A equação seguinte expressa a regra de Taylor, a mais conhecida regra de política monetária, utilizada por diversos Bancos Centrais que perseguem metas de inflação, explícitas ou implícitas, na atualidade:\n\ni_t = r* + π_t + α(π_t - π*) + β[(Y_t - Y*_t) / Y*_t] x 100\n\n(equação transcrita do caderno) em que i é a taxa de juros nominal básica de curto prazo, fixada pelo Banco Central; r* é a taxa de juros real neutra; π é a taxa de inflação efetivamente observada; π* é a meta de inflação; Y é o PIB real efetivo; Y* é o PIB real potencial (de pleno-emprego); α e β são os pesos concedidos pela autoridade monetária aos objetivos de alcançar a meta de inflação e de atingir o pleno-emprego, respectivamente; e os subscritos t são o período de tempo (anual).\n\nConsidere um Banco Central que maneje a política monetária, de acordo, estritamente, com a regra de Taylor, conferindo pesos iguais aos objetivos de manter a estabilidade de preços e de atingir o pleno-emprego, ou seja, α e β = 0,5. Admita, adicionalmente, que, ao decidir fixar a taxa de juros nominal básica de curto prazo i, o Conselho de Política Monetária (Copom) desse Banco Central baseie-se nos seguintes indicadores:\nr* = 4%\nπ_t = 6% a.a.\nπ* = 3% a.a.\n\nNa hipótese de que o hiato do produto seja igual a zero e o Banco Central se oriente pela regra de Taylor, o Copom deverá fixar a taxa nominal básica de juros de curto prazo i, de tal sorte que essa mesma taxa, em termos reais (isto é, a taxa de juros real básica de curto prazo, ex post), seja",
      {"A": "1,5 ponto percentual acima da taxa de juros real neutra",
       "B": "2,5 pontos percentuais acima da taxa de juros real neutra",
       "C": "5,5 pontos percentuais acima da taxa de juros real neutra",
       "D": "11,5 pontos percentuais acima da taxa de juros real neutra",
       "E": "igual à taxa de juros real neutra"},
      "A",
      "i = 4 + 6 + 0,5 x (6 - 3) + 0,5 x 0 = 11,5% ao ano. Juro real ex post = 11,5 - 6 = 5,5%, ou seja, 1,5 ponto acima da taxa neutra de 4%.",
      {"A": "Correta. Juro real de 5,5% contra neutro de 4%: 1,5 ponto acima.",
       "B": "Não resulta da regra com α = 0,5 e desvio de inflação de 3 pontos (0,5 x 3 = 1,5).",
       "C": "5,5% é o nível do juro real, não a distância dele em relação ao neutro.",
       "D": "11,5% é o juro nominal, não a diferença entre juro real e neutro.",
       "E": "Com inflação acima da meta, a regra exige juro real acima do neutro."},
      "Regra de Taylor: i = r* + π + α(π - π*) + β x hiato do produto"),

    q("economia", 58, ECONOMIA, "Modelo Mundell-Fleming: política fiscal com câmbio flutuante",
      "Na atualidade, a economia brasileira funciona sob o regime de câmbio flutuante e com elevada mobilidade (embora imperfeita) de capitais. Admita, então, que sejam válidas as hipóteses inerentes ao modelo de Mundell-Fleming (modelo IS-LM-BP) e que a economia se encontre em uma situação de equilíbrio inicial. Considere, adicionalmente, que o governo brasileiro adote uma política fiscal bastante expansionista, caracterizada pelo incremento de investimentos públicos.\n\nDe acordo com o modelo de Mundell-Fleming, os efeitos finais, decorrentes da referida política fiscal expansionista, sobre a taxa de juros, a taxa de câmbio Real/Dólar (R$/US$) e a renda agregada no país, comparativamente à situação prevalecente no equilíbrio inicial, serão, respectivamente, os seguintes:",
      {"A": "aumento, aumento e aumento", "B": "aumento, redução e nulo", "C": "aumento, redução e aumento",
       "D": "redução, aumento e aumento", "E": "redução, aumento e nulo"},
      "C",
      "A expansão fiscal desloca a IS para a direita e eleva o juro; o juro mais alto atrai capital e aprecia o real (a taxa R$/US$ cai). A apreciação reduz as exportações líquidas e anula parte do estímulo, mas, como a mobilidade é imperfeita, o efeito sobre a renda é positivo, não nulo.",
      {"A": "A entrada de capitais aprecia o real: a taxa R$/US$ cai, não sobe.",
       "B": "Renda inalterada é o resultado com mobilidade perfeita de capitais; com mobilidade imperfeita, a renda aumenta.",
       "C": "Correta. Juro sobe, real se aprecia (R$/US$ cai) e a renda aumenta, com expulsão parcial via câmbio.",
       "D": "A política fiscal expansionista eleva o juro, não o reduz.",
       "E": "Juro não cai e a renda não fica inalterada com mobilidade imperfeita."},
      "Modelo IS-LM-BP (Mundell-Fleming): política fiscal sob câmbio flutuante e mobilidade imperfeita de capitais"),
]


def validar(item):
    letras = sorted(item["options"])
    assert letras == ["A", "B", "C", "D", "E"], f"{item['id']}: alternativas {letras}"
    assert item["correct"] in item["options"], f"{item['id']}: gabarito fora das alternativas"
    assert sorted(item["option_explanations"]) == letras, f"{item['id']}: justificativas incompletas"
    assert item["option_explanations"][item["correct"]].startswith("Correta"), f"{item['id']}: justificativa do gabarito"
    for letra, texto in item["option_explanations"].items():
        if letra != item["correct"]:
            assert not texto.startswith("Correta"), f"{item['id']}: alternativa {letra} marcada como correta"


def conferir_gabarito_oficial():
    sys.path.insert(0, os.path.join(BASE, "dados", "cesgranrio_provas"))
    from analise_gabaritos_cesgranrio import segmentos_bndes
    segs, _ = segmentos_bndes()
    assert segs[0]["nome"].startswith("Conhecimentos Básicos") and segs[11]["nome"].startswith("Prova 11")
    oficial = {"basicos": {i + 1: r for i, r in enumerate(segs[0]["respostas"])},
               "economia": {36 + i: r for i, r in enumerate(segs[11]["respostas"])}}
    for item in QUESTOES:
        prova, n = item["id"][len(PREFIXO):].rsplit("_", 1)
        assert oficial[prova][int(n)] == item["correct"], f"{item['id']}: {item['correct']} x oficial {oficial[prova][int(n)]}"


def main():
    with open(ARQ, encoding="utf-8") as f:
        banco = json.load(f)
    backup = os.path.join(BASE, f"questions.backup_{date.today():%Y%m%d}_antes_lote_b3.json")
    if not os.path.exists(backup):
        shutil.copyfile(ARQ, backup)
    for item in QUESTOES:
        validar(item)
    conferir_gabarito_oficial()
    ids = [item["id"] for item in QUESTOES]
    assert len(ids) == len(set(ids)), "ids repetidos no lote"
    restantes = [x for x in banco if not str(x.get("id", "")).startswith(PREFIXO)]
    banco_novo = restantes + QUESTOES
    with open(ARQ, "w", encoding="utf-8") as f:
        json.dump(banco_novo, f, ensure_ascii=False, indent=2)
    print(f"Lote B3 (Economia, Estatística, Mat. Financeira e Adm. Pública, BNDES 2024): {len(QUESTOES)} questões (banco: {len(restantes)} -> {len(banco_novo)})")
    print(f"Backup: {os.path.basename(backup)}")


if __name__ == "__main__":
    main()
