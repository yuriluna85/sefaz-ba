"""Fase D, lote D2: discursivas reais da Cesgranrio (CNU 2024, blocos 2, 6 e 7; BNDES 2024, Ciência de Dados).

Fontes (cadernos e padrões de resposta oficiais baixados em 01/12/2026):
- CNU 2024, prova da manhã de 18/08/2024, caderno do gabarito 1, "Questão dissertativa" (texto dissertativo
  de 35 a 40 linhas, 100 pontos) dos blocos 2, 6 e 7; padrões em gov.br/gestao/pt-br/concursonacional/gabaritos-finais.
- BNDES 2024, prova discursiva da tarde de 13/10/2024, Analista / Ciência de Dados, questões 2 a 5.

Cuidados: os gráficos do bloco 2 e do bloco 7 são imagens e não foram reproduzidos (há aviso no contexto);
os valores do gráfico do bloco 6 foram lidos do PDF e associados aos anos pelas coordenadas. No padrão
oficial da questão 4 do BNDES (K-NN), as distâncias do ponto (2,3) aparecem trocadas entre (1,2) e (3,3);
o espelho registra a correção, sem alterar a classificação, que está certa.

Uso: python importar_discursivas_cesgranrio_d2.py   (idempotente)
"""
import json
import os
import shutil
from datetime import date

BASE = os.path.dirname(os.path.abspath(__file__))
ARQ = os.path.join(BASE, "discursivas.json")
PREFIXO = "cesg_disc_d2_"
URL_CNU = "https://www.gov.br/gestao/pt-br/concursonacional/caderno-de-provas-e-gabaritos"
URL_BNDES = "https://www.bndes.gov.br/wps/portal/site/home/quem-somos/trabalhar-no-bndes/concursos-selecao-publica-2024"
NOTA = "Formato real da Cesgranrio. Para a SEFAZ-BA, a existência e o formato da discursiva dependem do edital."
CNU_FORMATO = "Texto dissertativo contínuo de 35 a 40 linhas (questão única do bloco, 100 pontos)"
ITENS = "Questão com itens pontuados, resposta em folha própria (prova de 5 questões de 10 pontos, 4 horas)"
PREF_CNU = "Padrão de resposta oficial (CNU 2024, Cesgranrio), transcrito com pequenos cortes; a íntegra está no PDF oficial:\n\n"
PREF_BNDES = "Padrão de resposta oficial (BNDES 2024, Cesgranrio), transcrito com pequenos cortes; a íntegra está no PDF oficial:\n\n"


def disc(ident, category, subject, certame, source, origem, title, context, question, criteria, sample_answer, formato, pontuacao):
    return {
        "id": f"{PREFIXO}{ident}", "category": category, "subject": subject, "banca": "CESGRANRIO",
        "certame": certame, "source": source, "title": title, "context": context, "question": question,
        "criteria": criteria, "sample_answer": sample_answer, "padrao_oficial": True, "formato": formato,
        "pontuacao": pontuacao, "nota_formato": NOTA, "origem": origem, "lote": "D2",
    }


DISCURSIVAS = [
    disc("cnu2024_b2", "ti", "Dados e Visualização (Banco de Dados)", "CNU 2024",
         "Cesgranrio - CNU (2024) - Bloco 2 (Tecnologia, Dados e Informação), questão dissertativa", URL_CNU,
         "Visualização de dados e modelagem relacional: matrículas da educação infantil",
         "A publicação Censo Escolar da Educação Básica 2022: notas estatísticas é um levantamento estatístico anual coordenado pela Diretoria de Estatísticas Educacionais do Inep/Ministério da Educação, em parceria com o sistema educacional brasileiro, a partir de declarações obrigatórias para todos os estabelecimentos públicos e privados. É um documento essencial para a análise e planejamento das políticas educacionais no Brasil.\n\n"
         "Nesse documento, encontra-se o seguinte gráfico, que permite analisar a evolução das matrículas na educação infantil, segundo a rede de ensino, entre os anos de 2018 e 2022. (BRASIL. Inep. Censo da Educação Básica 2022: notas estatísticas. Brasília, DF: Inep, 2023. Adaptado.)\n\n"
         "Gráfico do caderno: não reproduzido aqui (imagem). Ele mostra a evolução anual, de 2018 a 2022, das matrículas na educação infantil nas redes pública e privada e do total, com o eixo vertical iniciando em zero; consulte o caderno oficial.",
         "Elabore um texto dissertativo contínuo de 35 a 40 linhas em que sejam abordados os seguintes aspectos:\n"
         "- a adequação da visualização oferecida pelo gráfico, considerando-se o objetivo de entender a evolução das matrículas em suas diferentes redes de ensino ao longo dos anos ali explicitados;\n"
         "- o motivo pelo qual o eixo vertical é apresentado a partir do valor zero, mencionando-se o impacto de escolher outro valor positivo na interpretação correta do gráfico;\n"
         "- a não obrigatoriedade de guardar a variável referente ao total de matrículas no caso de os dados serem guardados em um SGBD relacional;\n"
         "- a justificativa, também em relação a um SGBD relacional, para a possível adequação de guardar o valor correspondente ao total de matrículas;\n"
         "- o tipo de operação típica de um banco de dados relacional, presente no SQL, que poderia ser usado para calcular automaticamente o valor total e guardá-lo em uma coluna \"MATRICULASTOTAIS\" cada vez que fosse incluído um registro com os campos \"MATRICULASPUBLICAS\" e \"MATRICULASPRIVADAS\" preenchidos.\n(valor: 100,00 pontos)",
         {"Visualização": "Gráfico de linhas é adequado para acompanhar a evolução no tempo de cada rede e do total.",
          "Eixo a partir de zero": "Base em zero dá referência comum; outra base distorce visualmente as diferenças e exagera ou minimiza variações.",
          "Total não obrigatório": "O total pode ser calculado dinamicamente por expressão SQL a partir das matrículas públicas e privadas.",
          "Quando guardar o total": "Desempenho: grandes volumes, cálculo custoso, valor muito acessado e pouco alterado.",
          "Operação SQL": "Gatilho (trigger) que, a cada inclusão ou atualização, soma públicas e privadas e grava em MATRICULASTOTAIS."},
         PREF_CNU + "Espera-se que o candidato aborde os aspectos elencados a seguir. Um gráfico de linhas é adequado para comparar a evolução de duas variáveis e sua soma ao longo do tempo porque permite visualizar tendências; facilita o acompanhamento da evolução de cada modalidade (matrículas públicas e privadas) e da soma total.\n\n"
         "A base do gráfico no valor zero para o eixo vertical é crucial para uma interpretação correta porque fornece um ponto de referência comum para todas as variáveis. Se o gráfico não começar em zero, pode distorcer visualmente as diferenças e as mudanças ao longo do tempo, exagerando ou minimizando as variações reais.\n\n"
         "Em um modelo relacional, não é estritamente necessário armazenar a variável referente ao total de matrículas porque esse valor pode ser calculado dinamicamente a partir das matrículas individuais (públicas e privadas) usando uma expressão SQL. Pode ser interessante guardar esse valor por razões de desempenho, especialmente em sistemas com grandes volumes de dados onde cálculos dinâmicos podem ser custosos, ou quando o valor é acessado frequentemente e não muda com frequência, reduzindo a carga no sistema de banco de dados.\n\n"
         "Uma operação típica de banco de dados relacional para calcular automaticamente o valor total e armazená-lo em uma coluna \"MATRICULASTOTAIS\" seria o uso de um gatilho (trigger), configurado para que, cada vez que um registro seja inserido ou atualizado com valores nos campos \"MATRICULASPUBLICAS\" e \"MATRICULASPRIVADAS\", calcule a soma e atualize a coluna \"MATRICULASTOTAIS\" no mesmo registro.",
         CNU_FORMATO, "100,0 pontos"),

    disc("cnu2024_b6", "general", "Orçamento Público e Responsabilidade Fiscal", "CNU 2024",
         "Cesgranrio - CNU (2024) - Bloco 6 (Setores Econômicos e Regulação), questão dissertativa", URL_CNU,
         "Despesas sem cobertura orçamentária: restos a pagar, DEA e responsabilização do ordenador de despesa",
         "Ao longo dos últimos oito anos, uma entidade autárquica, cujas atividades são custeadas com recursos do orçamento do ministério ao qual está subordinada, sofreu severos cortes de recursos em seu orçamento discricionário, conforme ilustrado no gráfico do caderno (eixo x: ano; eixo y: orçamento discricionário, em milhões de reais). Valores do gráfico: 2012: 773; 2013: 735; 2014: 611; 2015: 606; 2016: 541; 2017: 487; 2018: 430; 2019: 389; 2020: 386; 2021: 299; 2022: 329.\n\n"
         "Apesar de ter efetuado diversas reduções em seus contratos e descontinuado alguns serviços, a entidade vem acumulando déficits ao longo desses anos, que resultam em atrasos e inadimplência nos pagamentos dos fornecedores de bens e serviços, além de deterioração do seu patrimônio e na qualidade dos serviços públicos prestados.\n\n"
         "No final do exercício financeiro de 2022, a entidade encerrou o ano com diversos problemas orçamentários e financeiros, incluindo despesas que foram efetivamente executadas, sem a devida cobertura orçamentária. Entre as diversas situações encontradas, destacam-se os seguintes exemplos:\n"
         "1. pendências em contrato de prestação de serviço continuado de vigilância armada, com faturamento mensal estimado em R$ 4,5 milhões: faturamento de outubro/2022 empenhado em valor integral; faturamentos de novembro e dezembro: não foram empenhados por falta de dotação.\n"
         "2. pendências em contrato de prestação de serviço continuado de limpeza e conservação, com faturamento mensal estimado em R$ 2,3 milhões: faturamentos dos meses de novembro e dezembro/2022 empenhados e liquidados.\n"
         "3. pendências em contrato de prestação de serviço de manutenção de áreas verdes no valor anual de R$ 2,4 milhões: contrato novo assinado em outubro/2022, com empenho de R$ 20 mil, mas o serviço não foi efetivamente iniciado até o final do exercício.\n\n"
         "Em vista dessas situações exemplificativas, o gestor da entidade solicitou da sua equipe assessora uma avaliação dos riscos a que estava exposto com a manutenção desses contratos sem cobertura orçamentária.",
         "Considerando essa situação hipotética e as orientações normativas sobre execução orçamentária e financeira, boas práticas de gestão orçamentária e responsabilidade fiscal, elabore um texto dissertativo contínuo de 35 a 40 linhas que:\n"
         "- indique, com o adequado fundamento, o tratamento a ser dado, em termos de execução orçamentária e financeira, às pendências de cada um dos contratos exemplificados, no encerramento de 2022 e no exercício de 2023;\n"
         "- aponte, com o adequado fundamento, duas ações do gestor, na condição de ordenador de despesa, que podem gerar riscos de responsabilização, associados às deficiências encontradas na gestão orçamentária e financeira da entidade;\n"
         "- indique que medidas podem ser adotadas para mitigar os riscos apontados.\n(Valor total: 100,0 pontos)",
         {"Contrato 1 (vigilância)": "Outubro empenhado e não liquidado: restos a pagar não processados em 2022, liquidados e pagos em 2023. Novembro e dezembro sem empenho: despesas de exercícios anteriores (DEA) em 2023, com reconhecimento de dívida.",
          "Contrato 2 (limpeza)": "Empenhados e liquidados: restos a pagar processados em 2022, pagos em 2023.",
          "Contrato 3 (áreas verdes)": "Serviço não prestado: cancelar o empenho (ou, alternativamente, inscrever em restos a pagar); faturas de 2023 como despesa do exercício, se o contrato for mantido.",
          "Duas ações com risco de responsabilização": "Duas entre: despesa sem prévio empenho ou acima do crédito (Lei 4.320, arts. 59 e 60); não verificar adequação ao orçamento (LRF, art. 16); não contingenciar; ordenar inscrição em restos a pagar de despesa não empenhada (Lei 10.028/2000).",
          "Medidas de mitigação": "Duas entre: aperfeiçoar o planejamento e as despesas essenciais; reduzir custos dos contratos e melhorar a fiscalização; buscar receitas para suplementar créditos; suspender contratos não essenciais sem empenho suficiente."},
         PREF_CNU + "Espera-se que o candidato desenvolva sua dissertação, abordando os aspectos a seguir.\n\n"
         "Pendência 1: no encerramento de 2022, o faturamento de outubro/2022 deve ser inscrito em restos a pagar não processados, uma vez que não há indicação de que já foi formalmente liquidado; em 2023, deverá ser liquidado e pago em decorrência dessa inscrição. Os faturamentos de novembro e dezembro/2022 deverão ser tratados em 2023 como despesas de exercícios anteriores (DEA), despesas não processadas na época própria, e poderão ser pagos com fundamento em instrumento de reconhecimento de dívida.\n\n"
         "Pendência 2: no encerramento de 2022, os faturamentos de novembro e dezembro/2022 deverão ser inscritos em restos a pagar processados, uma vez que foram empenhados e liquidados; em 2023, deverão ser pagos em decorrência dessa inscrição.\n\n"
         "Pendência 3: no encerramento de 2022, o valor do empenho poderá ser cancelado, uma vez que há elementos que indicam que o serviço não foi prestado; alternativamente, a despesa poderá ser inscrita em restos a pagar. Em 2023, caso o contrato seja mantido, os valores faturados em 2023 deverão ser processados como despesa do exercício.\n\n"
         "Ações do gestor que podem gerar riscos de responsabilização (duas, sem necessariamente citar as leis): autorizar despesas sem prévio empenho ou que excedam o limite de crédito concedido (Lei nº 4.320/1964, arts. 59 e 60); deixar de verificar a adequação entre o valor empenhado e o orçamento autorizado (LC nº 101/2000, art. 16); deixar de contingenciar ou ajustar despesas programadas, comprometendo as programações dos exercícios seguintes; ordenar a inscrição em restos a pagar de despesa não previamente empenhada (Lei nº 10.028/2000).\n\n"
         "Medidas para mitigar os riscos (duas): aperfeiçoar o processo de planejamento, identificando as despesas essenciais e ajustando-se ao orçamento; reduzir os custos dos contratos, melhorando a fiscalização e a eficiência na alocação dos postos de serviço; buscar novas fontes de receita que permitam a suplementação dos créditos; suspender contratos não essenciais que não possam ser suficientemente empenhados.",
         CNU_FORMATO, "100,0 pontos"),

    disc("cnu2024_b7", "general", "Administração Pública e Políticas Públicas", "CNU 2024",
         "Cesgranrio - CNU (2024) - Bloco 7 (Gestão Governamental e Administração Pública), questão dissertativa", URL_CNU,
         "Implementação de política pública: burocrata de nível de rua, dimensões estrutural e individual e controles",
         "Texto 1 (resumo e trechos; PESQUISA do CNJ destaca problemas de saúde e ameaças contra a vida nas prisões do Brasil. Agência CNJ de Notícias, 12 maio 2023. Adaptado): o levantamento \"Letalidade prisional: uma questão de justiça e saúde pública\", do CNJ, sintetiza a realidade das prisões: \"morre-se muito, sabe-se pouco, registra-se quase nada; praticamente não se responsabiliza, tampouco se repara\". O tempo médio de vida depois da saída da prisão é de 548 dias, e 28% dessas mortes ocorrem em eventos violentos. Dos falecimentos nas cadeias pesquisadas, 62% tiveram como causa insuficiência cardíaca, sepse, pneumonia e tuberculose. O texto relata dificuldades no registro dos óbitos e na garantia de direitos, e afirma que o agente penitenciário, identificado como \"burocrata de nível de rua\", atua como intermediador de todas as atividades ligadas aos presos (acesso a bens e serviços, saídas, contato com as famílias) e responde pelo tipo de experiência de aprisionamento: \"humana, indiferente ou brutal\". A chance de os presos contraírem tuberculose é 30 vezes maior que a do resto da população, agravada por celas com pouca luz e ventilação, umidade, mofo, má alimentação e falta de higiene.\n\n"
         "Texto 2: o Ministério da Saúde aprovou em 2014 a Política Nacional de Atenção Integral à Saúde das Pessoas Privadas de Liberdade no Sistema Prisional (PNAISP), mas números do sistema prisional ainda apontam limitações. Gráficos do Sistema Prisional em Números (CNMP), por região, sobre presos com doenças infectocontagiosas e sexualmente transmissíveis, distribuição de medicamentos e assistência médica: não reproduzidos aqui (imagens); consulte o caderno oficial. Segundo o próprio enunciado, a análise dos gráficos mostra o elevado adoecimento da população prisional em contraste com os percentuais de distribuição de medicamentos e de assistência médica.",
         "Frente aos dilemas na implementação da PNAISP, redija um texto dissertativo contínuo de 35 a 40 linhas sobre a situação descrita analisando:\n"
         "- o papel dos agentes penitenciários (burocratas de nível de rua) e como sua discricionariedade pode afetar a implementação da política;\n"
         "- dois aspectos que caracterizam cada uma das dimensões que ocorrem na implementação da política: estrutural e individual;\n"
         "- como o controle interno pode contribuir para resolução do problema de implementação da política;\n"
         "- como o controle externo pode contribuir para resolução do problema de implementação da política.\n(Valor total: 100,0 pontos)",
         {"Burocrata de nível de rua": "Papel do agente penitenciário na implementação da PNAISP e como sua discricionariedade (abuso de poder, restrições, má conduta) afeta o acesso à saúde, contrastando os textos 1 e 2.",
          "Dimensão estrutural (dois aspectos)": "Ambiguidades e brechas da política; inadequação de planos, regras e hierarquias; insuficiência de recursos; condições estruturais inadequadas do serviço prisional.",
          "Dimensão individual (dois aspectos)": "Fatores comportamentais; incentivos intrínsecos ou extrínsecos; valores, crenças e ideologias; mecanismos de enfrentamento, esquiva ou negligência; adaptação ou distorção da política.",
          "Controle interno": "CF, arts. 70 a 74: mecanismos do Executivo de acompanhamento, avaliação da política, auditoria interna e indicadores.",
          "Controle externo": "CF, arts. 70 a 74: Legislativo com auxílio dos órgãos de controle, relatórios de auditoria, fiscalização e comissões externas."},
         PREF_CNU + "Espera-se que o candidato aborde os aspectos a seguir.\n\n"
         "O papel do agente de nível de rua (agente penitenciário) na implementação da política pública (PNAISP) para garantia dos direitos previstos na política, contrastando as informações dos textos 1 e 2. Deve apontar formas de como a discricionariedade do agente penitenciário na implementação (abuso de poder, imposição de restrições, prejuízos diversos, má conduta) pode afetar a garantia do acesso ao cuidado de saúde integral de pessoas privadas de liberdade.\n\n"
         "Ao analisar cada dimensão, o candidato deve abordar dois aspectos. Dimensão estrutural: ambiguidades e brechas na política; inadequações de planos, regras e hierarquias organizacionais; insuficiência de recursos (físicos, financeiros, logísticos e de pessoal); inadequação das condições estruturais de prestação do serviço prisional. Dimensão individual: fatores comportamentais; incentivos intrínsecos ou extrínsecos, formais e informais, positivos e/ou negativos; influências de variáveis cognitivas, valores, crenças e ideologias; mecanismos psicológicos de enfrentamento, esquiva ou negligência de responsabilidades; condições de adaptação ou distorção da política.\n\n"
         "O candidato deve analisar o modo como o controle interno, segundo a Constituição Federal de 1988, arts. 70 a 74, e/ou regulamentações específicas, pode contribuir para resolver o problema de implementação: descrições de sistemas ou ações no âmbito do Poder Executivo, com foco em mecanismos de controle e fiscalização para acompanhamento, avaliação da adequação da política, auditoria interna e avaliação de indicadores.\n\n"
         "O candidato deve analisar o modo como o controle externo, segundo a Constituição Federal de 1988, arts. 70 a 74, e/ou regulamentações específicas, pode contribuir: descrições de sistemas ou ações no âmbito do Poder Legislativo e auxílio de órgãos de controle, para produção de relatórios de auditoria, fiscalização e avaliação de casos extremos por comissões externas.",
         CNU_FORMATO, "100,0 pontos"),

    disc("bndes2024_dados_q2", "general", "Matemática Financeira (análise de investimentos)", "BNDES 2024",
         "Cesgranrio - BNDES (2024) - Analista / Ciência de Dados, Prova Discursiva, questão 2", URL_BNDES,
         "TMA, TIR e VPL na escolha entre dois projetos",
         "Uma empresa, cuja Taxa Mínima de Atratividade (TMA) é de 6% ao ano, dispõe de duas alternativas de investimento.\n\n"
         "Projeto 1: investimento inicial de R$ 20.000,00, que propiciará saldos anuais de R$ 3.116,00, durante 10 anos. Taxa Interna de Retorno (TIR) = 9%. Valor Presente Líquido (VPL) = R$ 2.933,00.\n\n"
         "Projeto 2: investimento inicial de R$ 10.000,00, que propiciará saldos anuais de R$ 1.628,00, durante 10 anos. Taxa Interna de Retorno (TIR) = 10%. Valor Presente Líquido (VPL) = R$ 1.982,00.",
         "Considerando essas informações,\n"
         "a) explique o papel da Taxa Mínima de Atratividade na análise dos projetos 1 e 2. (Valor: 2,0 pontos)\n"
         "b) explique no que consiste o método da TIR e se, de acordo com ele, os projetos 1 e 2 são viáveis. Justifique a sua resposta. (Valor: 4,0 pontos)\n"
         "c) explique no que consiste o método do VPL e indique qual seria o projeto preferível, se 1 ou 2, de acordo com essa metodologia. Justifique a sua resposta. (Valor: 4,0 pontos)",
         {"a) TMA (2,0 pontos)": "Retorno mínimo exigido (custo de oportunidade de aplicações correntes e de pouco risco); com TMA de 6%, os dois projetos superam o mínimo.",
          "b) TIR (4,0 pontos)": "Taxa que zera o VPL; os dois projetos são viáveis porque a TIR (9% e 10%) supera a TMA de 6%.",
          "c) VPL (4,0 pontos)": "Valor presente dos fluxos descontados pela TMA menos o investimento; o Projeto 1 é preferível, com VPL maior (R$ 2.933,00 contra R$ 1.982,00)."},
         PREF_BNDES + "a) O candidato deverá explicar que uma proposta, para ser atrativa, deve render no mínimo a taxa de juros equivalente à rentabilidade das aplicações correntes e de pouco risco: essa é a Taxa Mínima de Atratividade (TMA). Como a TMA da empresa é 6%, qualquer projeto com retorno superior a 6% seria viável. Nos projetos 1 e 2, as duas alternativas apresentam TIR maior do que a TMA e, portanto, ambas seriam atrativas.\n\n"
         "b) O método da TIR permite analisar a viabilidade dos projetos a partir da estimativa inicial e de retorno. Pela TIR, os dois projetos são viáveis: quanto maior a TIR, mais indicado é o investimento, e a TIR dos dois é positiva e maior do que a TMA.\n\n"
         "c) O VPL é um método aplicado para identificar o valor presente de pagamentos futuros, excluindo a taxa de custo de capital. O VPL do Projeto 1 é R$ 2.933,00 e o do Projeto 2 é R$ 1.982,00; o Projeto 1 é a melhor alternativa, pois seu VPL é maior.",
         ITENS, "10,0 pontos"),

    disc("bndes2024_dados_q3", "ti", "Inteligência Artificial (governança e ética)", "BNDES 2024",
         "Cesgranrio - BNDES (2024) - Analista / Ciência de Dados, Prova Discursiva, questão 3", URL_BNDES,
         "Governança de IA: justiça e equidade em reconhecimento facial",
         "Segundo um estudo das pesquisadoras Joy Buolamwini e Timnit Gebru, os softwares de reconhecimento facial comerciais nunca erram mais de 0,8% quando a face é de um homem de pele clara, mas erram até 34% quando a face é de uma mulher negra. Isso pode ter efeito no direito de acesso a prédios privados ou públicos, e até levar a prisão indevida, como relatado por O Globo no artigo \"Prisões por reconhecimento facial avançam pelo país, mas erros em série desafiam tecnologia de combate ao crime\", no qual se discute como o avanço dessa tecnologia baseada em inteligência artificial (IA) traz desafios no uso do método.",
         "A partir dos elementos oferecidos, descreva, no âmbito da governança de IA, os conceitos de justiça e de equidade e explique como eles se aplicam no caso de um software de reconhecimento facial destinado a permitir a entrada em um prédio público. (Valor: 10,0 pontos)",
         {"Justiça": "Tratamento imparcial e igualitário, independentemente de cor da pele, gênero ou etnia; sistema projetado para evitar discriminação.",
          "Equidade": "Grupos diferentes podem exigir abordagens diferenciadas para resultados justos; foco na igualdade de resultados, considerando desigualdades preexistentes.",
          "Aplicação ao caso": "Sistema igualmente preciso para todos; medidas para grupos mais sujeitos a erro, como ajuste dos algoritmos e verificação adicional."},
         PREF_BNDES + "Justiça refere-se à garantia de tratamento imparcial e igualitário para todos os indivíduos, independentemente de suas características pessoais, como cor da pele, gênero ou etnia. No contexto de sistemas de reconhecimento facial, a justiça implica que a tecnologia deve ser projetada e utilizada de maneira a evitar discriminação ou preconceitos que possam levar a resultados injustos.\n\n"
         "Equidade envolve o reconhecimento de que diferentes grupos de pessoas podem ter necessidades distintas e, portanto, podem exigir abordagens diferenciadas para garantir resultados justos. Enquanto a justiça enfoca a igualdade de tratamento, a equidade enfoca a igualdade de resultados, levando em consideração as desigualdades preexistentes.\n\n"
         "No contexto de um sistema de reconhecimento facial utilizado para controlar a entrada em um prédio público, é fundamental que os princípios de justiça e equidade sejam rigorosamente aplicados, de maneira imparcial, garantindo que o sistema seja igualmente preciso para todos. Grupos mais vulneráveis a erros desses sistemas requerem medidas específicas para corrigir essas disparidades, como ajustes nos algoritmos ou verificações adicionais.",
         "Questão única de 10 pontos, resposta em folha própria (prova de 5 questões de 10 pontos, 4 horas)", "10,0 pontos"),

    disc("bndes2024_dados_q4", "ti", "Aprendizado de Máquina (K-NN)", "BNDES 2024",
         "Cesgranrio - BNDES (2024) - Analista / Ciência de Dados, Prova Discursiva, questão 4", URL_BNDES,
         "Classificação com K-NN (K = 3) em pontos do plano",
         "Considere o seguinte conjunto de pontos no espaço R2, onde os pontos foram classificados em duas classes: positiva (+) e negativa (-).\n\n"
         "Classe Positiva (+): P1 = (1,2); P2 = (4,4); P3 = (8,9); P4 = (9,7)\n"
         "Classe Negativa (-): N1 = (3,3); N2 = (5,5); N3 = (7,6); N4 = (6,8)",
         "Utilizando-se dos elementos oferecidos,\n"
         "a) desenhe um gráfico de dispersão com todos os pontos com a classe conhecida, indicando suas classes. (Valor: 4,0 pontos)\n"
         "b) determine as classes dos pontos (2,3) e (8,8) de acordo com o algoritmo K-NN, usando K=3 e usando o conjunto de pontos original como base de dados. (Valor: 6,0 pontos)",
         {"a) Gráfico de dispersão (4,0 pontos)": "Os oito pontos no plano, com a classe de cada um indicada (por símbolo ou cor).",
          "b) K-NN com K = 3 (6,0 pontos)": "Ponto (8,8): vizinhos (8,9) +, d = 1; (9,7) +, d = raiz de 2; (6,8) -, d = 2; logo positivo. Ponto (2,3): vizinhos (3,3) -, d = 1; (1,2) +, d = raiz de 2; (4,4) +, d = raiz de 5; logo positivo. Observação: o padrão oficial lista para (2,3) as distâncias de (1,2) e (3,3) trocadas; a classificação não muda."},
         PREF_BNDES + "a) Gráfico de dispersão com os pontos e suas classes (figura no padrão oficial). (Valor: 4,0 pontos)\n\n"
         "b) O algoritmo KNN com K=3 classifica um ponto novo de acordo com a classe mais frequente nos 3 pontos mais próximos a ele. O ponto (8,8) é mais próximo de (8,9), (9,7) e (6,8), com distâncias respectivas 1, raiz de 2 e 2; o quarto ponto mais próximo é (7,6), com d = raiz de 5. (8,8) é classificado como positivo. O ponto (2,3) é mais próximo de (1,2), (3,3) e (4,4), com distâncias respectivas 1, raiz de 2 e raiz de 5 [conforme o padrão; na verdade, (3,3) está a 1 e (1,2) a raiz de 2]. O ponto (2,3) é classificado como positivo. Além da distância euclidiana, podem ser usadas outras. (Valor: 6,0 pontos)",
         ITENS, "10,0 pontos"),

    disc("bndes2024_dados_q5", "ti", "Formatos de Dados (JSON e XML)", "BNDES 2024",
         "Cesgranrio - BNDES (2024) - Analista / Ciência de Dados, Prova Discursiva, questão 5", URL_BNDES,
         "Conversão de JSON para XML equivalente",
         "Um analista de sistemas foi encarregado de integrar duas plataformas de uma grande empresa. A primeira plataforma gera dados macroeconômicos em formato JSON, enquanto a segunda é um sistema legado que só aceita dados em formato XML. Ambos os sistemas, porém, usam exatamente os mesmos dados. Para garantir que o sistema legado consiga processar corretamente as informações, o analista precisa realizar a conversão dos dados entre os formatos.\n\n"
         "Considere o seguinte JSON, que contém informações macroeconômicas do Brasil para o ano de 2023:\n"
         "{ \"pais\": \"Brasil\", \"ano\": 2023, \"indicadores\": { \"PIB\": { \"valor\": 3.1, \"unidade\": \"trilhões USD\" }, \"inflacao\": { \"valor\": 4.5, \"unidade\": \"percentual\" }, \"desemprego\": { \"valor\": 8.2, \"unidade\": \"percentual\" } } }",
         "Construa uma estrutura XML correta e completa, exatamente equivalente, que represente essas mesmas informações macroeconômicas, de forma que o sistema legado possa processá-las. Além de manter a hierarquia exata, todos os pares campos-valor devem ser mapeados em elementos e conteúdos. Todas essas informações, no XML, devem estar dentro do elemento raiz <macroeconomia>. (Valor: 10,0 pontos)",
         {"Estrutura": "Elemento raiz <macroeconomia>, com pais e ano, e indicadores aninhando PIB, inflacao e desemprego, cada um com valor e unidade.",
          "Equivalência": "Mesma hierarquia do JSON; cada par campo-valor vira elemento com conteúdo; XML bem formado."},
         PREF_BNDES + "Espera-se que o candidato siga o modelo XML abaixo.\n"
         "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<macroeconomia>\n  <pais>Brasil</pais>\n  <ano>2023</ano>\n  <indicadores>\n    <PIB>\n      <valor>3.1</valor>\n      <unidade>trilhões USD</unidade>\n    </PIB>\n    <inflacao>\n      <valor>4.5</valor>\n      <unidade>percentual</unidade>\n    </inflacao>\n    <desemprego>\n      <valor>8.2</valor>\n      <unidade>percentual</unidade>\n    </desemprego>\n  </indicadores>\n</macroeconomia>",
         "Questão única de 10 pontos, resposta em folha própria (prova de 5 questões de 10 pontos, 4 horas)", "10,0 pontos"),
]


def validar(d):
    for campo in ("id", "category", "subject", "banca", "title", "context", "question", "criteria", "sample_answer"):
        assert d.get(campo), f"{d.get('id')}: campo {campo} vazio"
    assert d["category"] in ("ti", "general"), d["id"]
    assert d["sample_answer"].startswith("Padrão de resposta oficial"), d["id"]


def conferir_knn():
    pos = [(1, 2), (4, 4), (8, 9), (9, 7)]
    neg = [(3, 3), (5, 5), (7, 6), (6, 8)]
    base = [(p, "+") for p in pos] + [(n, "-") for n in neg]
    for alvo in ((2, 3), (8, 8)):
        viz = sorted(base, key=lambda t: (t[0][0] - alvo[0]) ** 2 + (t[0][1] - alvo[1]) ** 2)[:3]
        assert sum(1 for _, c in viz if c == "+") >= 2, alvo


def main():
    conferir_knn()
    with open(ARQ, encoding="utf-8") as f:
        banco = json.load(f)
    backup = os.path.join(BASE, f"discursivas.backup_{date.today():%Y%m%d}_antes_d2.json")
    if not os.path.exists(backup):
        shutil.copyfile(ARQ, backup)
    for d in DISCURSIVAS:
        validar(d)
    ids = [d["id"] for d in DISCURSIVAS]
    assert len(ids) == len(set(ids))
    restantes = [x for x in banco if not str(x.get("id", "")).startswith(PREFIXO)]
    novo = restantes + DISCURSIVAS
    with open(ARQ, "w", encoding="utf-8") as f:
        json.dump(novo, f, ensure_ascii=False, indent=2)
    print(f"Lote D2 (discursivas Cesgranrio, CNU e BNDES): {len(DISCURSIVAS)} (discursivas: {len(restantes)} -> {len(novo)})")
    print(f"Backup: {os.path.basename(backup)}")


if __name__ == "__main__":
    main()
