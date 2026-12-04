"""Fase D, lote D1: discursivas reais da Cesgranrio (BNDES 2024) no discursivas.json.

Fonte: BNDES, Seleção Pública Edital nº 01/2024 (Fundação Cesgranrio), prova discursiva da tarde de
13/10/2024 (5 questões de 10 pontos, 4 horas). Cadernos e "padrão de resposta" baixados da página
oficial do BNDES em 01/12/2026 (cópias em dados/cesgranrio_provas/bndes2024/).

Entram: questão 1 (transversal, comum a todos os perfis: texto dissertativo de 20 a 25 linhas),
Ciências Contábeis 3, 4 e 5 e Cibersegurança 2, 3, 4 e 5. Ciências Contábeis 2 ficou de fora por tratar
do Cosif (específico de instituição financeira). Os enunciados e os padrões de resposta são transcritos
do material oficial. Na questão 1, os textos de terceiros entram por trechos e resumo, com a referência,
e o Gráfico 2 (linha do tempo de emissões per capita) é indicado, não reproduzido.

Uso: python importar_discursivas_cesgranrio_d1.py   (idempotente: substitui o lote se já existir)
"""
import json
import os
import shutil
from datetime import date

BASE = os.path.dirname(os.path.abspath(__file__))
ARQ = os.path.join(BASE, "discursivas.json")
PREFIXO = "cesg_disc_bndes2024_"
URL = "https://www.bndes.gov.br/wps/portal/site/home/quem-somos/trabalhar-no-bndes/concursos-selecao-publica-2024"
NOTA = "Formato real da Cesgranrio (BNDES 2024). Para a SEFAZ-BA, a existência e o formato da discursiva dependem do edital."
ITENS = "Questão com itens pontuados, resposta em folha própria (prova de 5 questões de 10 pontos, 4 horas)"


def disc(ident, category, subject, title, context, question, criteria, sample_answer, formato, source):
    return {
        "id": f"{PREFIXO}{ident}", "category": category, "subject": subject, "banca": "CESGRANRIO",
        "certame": "BNDES 2024", "source": source, "title": title, "context": context, "question": question,
        "criteria": criteria, "sample_answer": sample_answer, "padrao_oficial": True,
        "formato": formato, "pontuacao": "10,0 pontos", "nota_formato": NOTA, "origem": URL, "lote": "D1",
    }


DISCURSIVAS = [
    disc("transversal_q1", "general", "Conhecimentos Transversais (texto dissertativo)",
         "ODS, emissões de gases de efeito estufa e responsabilidade socioambiental no setor financeiro",
         "Texto-base do caderno (resumo e trechos; texto adaptado de NAÇÕES UNIDAS BRASIL, ODS, acesso em 3 ago. 2024):\n\n"
         "\"Os Objetivos de Desenvolvimento Sustentável (ODS) da Organização das Nações Unidas (ONU) se voltam a orientar a ação global para acabar com a pobreza, proteger o meio ambiente e o clima e garantir que as pessoas, em todos os lugares, possam desfrutar de paz e de prosperidade.\" No Brasil, a ONU implementa 300 atividades-chave, com 188,3 milhões de dólares em recursos.\n\n"
         "Gráfico 1 (Recursos investidos pela ONU em 2024, percentual do total): 1 Erradicação da pobreza 4,7%; 2 Fome zero e agricultura sustentável 8%; 3 Saúde e bem-estar 7,7%; 4 Educação de qualidade 6,9%; 5 Igualdade de gênero 5,4%; 6 Água potável e saneamento 3%; 7 Energia limpa e acessível 0,7%; 8 Trabalho decente e crescimento econômico 7,9%; 9 Indústria, inovação e infraestrutura 3%; 10 Redução das desigualdades 2,8%; 11 Cidades e comunidades sustentáveis 7,7%; 12 Consumo e produção responsáveis 1,8%; 13 Ação contra a mudança global do clima 3,6%; 14 Vida na água 0,3%; 15 Vida terrestre 5,7%; 16 Paz, justiça e instituições eficazes 18,9%; 17 Parcerias e meios de implementação 11,9%.\n\n"
         "O texto destaca a interdependência dos ODS (por exemplo, o ODS 13, clima, ligado ao ODS 7, energia) e o caráter complementar e não obrigatório do ODS 13 diante dos acordos internacionais sobre emissões. Sobre os países: a China ultrapassou os EUA como maior emissor de CO2 em 2005, em termos totais, mas não per capita, com 60% de sua energia elétrica de fonte fóssil; globalmente, as emissões per capita não aumentam desde 2010; os países com taxas per capita mais altas têm altas emissões em energia e uso do solo; no Brasil, a redução resultou do aumento de fontes renováveis na matriz (hidrelétricas e eólicas) e da queda significativa do desmatamento, com políticas de proteção da Amazônia.\n\n"
         "Gráfico 2 do caderno (emissões per capita dos 10 maiores emissores, 1990 a 2019, com Estados Unidos, China, Brasil e outros; fonte Climate Watch): não reproduzido aqui; consulte o caderno oficial.\n\n"
         "No nível organizacional, o texto cita a força-tarefa do Pacto Global da ONU com diretores financeiros de grandes empresas e a Política de Responsabilidade Social, Ambiental e Climática (PRSAC), que o Conselho Monetário Nacional exige das instituições autorizadas pelo Banco Central, orientada para a transição a uma economia de baixo carbono e para a redução dos impactos de eventos climáticos.",
         "Considerando os cenários nos níveis global, nacional e organizacional, elabore um texto dissertativo contínuo de 20 a 25 linhas que:\n"
         "- contraste os maiores e menores investimentos da ONU, em 2024, destacando a interdependência entre os ODS;\n"
         "- explique as mudanças nos perfis de contribuição do Brasil, Estados Unidos da América e China quanto às emissões de GEE, nas últimas décadas;\n"
         "- proponha duas ações de organizações do setor financeiro no Brasil em uma PRSAC.\n(Valor: 10,0 pontos)",
         {"Contraste dos investimentos e interdependência": "Apontar os menores investimentos (ODS 14, 0,3%; ODS 7, 0,7%; ODS 12, 1,8%) e os maiores (ODS 16, 18,9%; ODS 17, 11,9%; ODS 2 e ODS 8), e relacionar ODS de menor investimento a ODS de investimento maior, nos aspectos social, econômico, cultural ou ambiental.",
          "Perfis de emissão de Brasil, EUA e China": "Brasil: queda das emissões per capita, ligada a fontes renováveis e à redução do desmatamento. EUA: maior emissão per capita, com reduções graduais. China: crescimento das emissões em função da matriz energética, tornando-se o maior emissor em termos totais.",
          "Duas ações de uma PRSAC": "Propor duas ações de instituições financeiras, como financiamento à transição energética, apoio a ativos ambientais (créditos de carbono), avaliação de risco climático na carteira, inclusão financeira e ações de diversidade e inclusão.",
          "Formato": "Texto dissertativo contínuo de 20 a 25 linhas, articulando os três níveis (global, nacional e organizacional)."},
         "Padrão de resposta oficial (BNDES 2024, Cesgranrio), em síntese fiel:\n\n"
         "O candidato deverá ser capaz de analisar o gráfico e sua legenda, apontando os menores investimentos em 2024 da ONU, por exemplo: ODS 14, Vida na Água (0,3%); ODS 7, Energia Limpa e Acessível (0,7%); ODS 12, Consumo e Produção Responsáveis (1,8%). O gráfico revela que as áreas com maiores investimentos são aquelas diretamente relacionadas aos desenvolvimentos socioculturais e econômicos, bem como à garantia de direitos humanos, tais como: ODS 16, Paz, Justiça e Instituições Eficazes (18,9%); ODS 17, Parcerias e Meios de Implementação (11,9%); ODS 2, Fome zero e agricultura sustentável; ODS 8, Trabalho decente e crescimento econômico. Alguns ODS, apesar de receberem menores investimentos, destacam-se pela interdependência com algum ODS de investimento um pouco maior. Qualquer associação e interdependência entre os aspectos social, econômico, cultural ou ambiental entre os ODS será positivamente avaliada.\n\n"
         "No Brasil, o perfil de redução nas emissões de GEE per capita apresenta queda entre 2008 e 2012, atrelada ao aumento de fontes renováveis na matriz energética, à diminuição das taxas de desmatamento e a medidas para proteger a Amazônia. Os EUA possuem o maior indicador per capita de emissões de GEE, mas apresentam reduções graduais a partir do mesmo período. Em contraste, a China mantém taxas de crescimento em função da matriz energética e de práticas de determinados setores econômicos, tornando-se o maior emissor do mundo.\n\n"
         "Duas possíveis ações de organizações do setor financeiro no Brasil em uma PRSAC, entre outras: gestão responsável (inovações nas operações e parcerias com a cadeia de fornecedores); inclusão e empreendedorismo (produtos de educação e inclusão financeira, apoio a micro e pequenos empreendedores); energias renováveis e infraestrutura (financiamento da transição energética, saneamento e cidades sustentáveis); incentivo ao mercado de ativos ambientais (projetos de fomento à conservação, instrumentos de lastro verde como créditos de carbono); apoio a culturas sustentáveis (cacau, açaí, castanha); mudanças climáticas (percentual da carteira que avalia impactos climáticos); ações de diversidade, equidade e inclusão (gênero, raça e PcD).",
         "Texto dissertativo contínuo de 20 a 25 linhas sobre dados (gráficos e textos de apoio)",
         "Cesgranrio - BNDES (2024) - Prova Discursiva, questão 1 (Conhecimentos Transversais, comum a todos os perfis)"),

    disc("contabeis_q3", "general", "Contabilidade Gerencial (orçamento empresarial)",
         "Controle orçamentário: indicadores, variações e tipos de orçamento",
         "\"Controle orçamentário é um instrumento da contabilidade gerencial que deve permitir à organização identificar quão próximos estão seus resultados em relação ao que planejou para dado período.\" (FREZATTI, Fábio. Orçamento empresarial: planejamento e controle gerencial. 6. ed. São Paulo: Atlas, 2023.)",
         "Para o Orçamento Empresarial utilizado como instrumento de controle, considere a explanação acima. No contexto de controle orçamentário e da integração do orçamento com a contabilidade, proceda do seguinte modo:\n"
         "a) apresente quatro indicadores que podem ser medidos e acompanhados no controle orçamentário e que estão ligados aos relatórios contábeis. (Valor: 4,0 pontos)\n"
         "b) apresente dois tipos de variações significativas. (Valor: 1,5 ponto)\n"
         "c) considerando que, uma vez identificada a variação, o tratamento a ser dado na revisão do processo de planejamento é uma definição que depende da forma como a organização entende o mesmo, apresente os três tipos extremos de orçamento que podem ser classificados e explique o funcionamento de cada um deles. (Valor: 4,5 pontos)",
         {"a) Quatro indicadores (4,0 pontos)": "Quatro entre: retorno sobre o patrimônio líquido, lucro líquido contábil, lucro residual, geração de caixa, distribuição de dividendos e EBITDA.",
          "b) Dois tipos de variação significativa (1,5 ponto)": "Dois entre: variações por erros de informação; por decisões administrativas; por decisões não controláveis, embora identificadas; cujas causas precisas não tenham sido estabelecidas.",
          "c) Três tipos extremos de orçamento (4,5 pontos)": "Rígido, SWAT (ultraflexível) e misto, com o funcionamento de cada um."},
         "Padrão de resposta oficial (BNDES 2024, Cesgranrio), transcrito com pequenos cortes; a íntegra está no PDF oficial:\n\n"
         "a) Espera-se que o candidato mencione quatro dos indicadores a seguir: Retorno sobre o Patrimônio Líquido; Lucro líquido contábil; Lucro residual; Geração de caixa; Distribuição de dividendos; EBITDA.\n\n"
         "b) Variações significativas: por causa de erros de informações; por causa de decisões administrativas; decisões não controláveis, embora identificadas; cujas causas precisas não tenham sido estabelecidas.\n\n"
         "c) Tipo rígido: considera-se que o orçamento anual é o compromisso com os acionistas, tendo que ser atingido em todas as suas linhas. Esse tipo, em extremo, é apenas teórico; ter desempenho positivo implica que todas as linhas de resultado sejam atingidas, o que é de difícil verificação, a longo e a curto prazo. Tipo SWAT (ou ultraflexível): cobra-se o resultado da última linha, do lucro, enquanto as demais linhas podem ser ajustadas, dependendo do bom senso do gestor; permite que a melhor perspectiva de receita libere automaticamente maiores gastos, por exemplo, e tem o inconveniente de privilegiar o curto prazo em detrimento do longo prazo. Tipo misto: é o que melhor dosagem apresenta para os dois horizontes; as variações são permitidas e consideradas dentro de faixas, dependendo do nível de controlabilidade de cada uma delas.",
         ITENS, "Cesgranrio - BNDES (2024) - Analista / Ciências Contábeis, Prova Discursiva, questão 3"),

    disc("contabeis_q4", "general", "Contabilidade Avançada (combinação de negócios)",
         "Combinação de negócios: identificação do adquirente, mais-valia e goodwill (CPC 15 e CPC 36)",
         "Em 5 de dezembro de 2024, a empresa WY S.A. adquiriu 100% do capital votante da empresa XZ S.A., fintech especializada em soluções bancárias. O fechamento da operação entre as partes independentes ocorreu em 18 de dezembro de 2024, após o cumprimento de determinadas condições precedentes, habituais em operações de natureza similar. O valor justo do preço de aquisição foi de R$ 17.000.000, tendo sido pagos à vista. O valor do Patrimônio Líquido da XZ era de R$ 400.000.\n\n"
         "A empresa WY S.A., através de avaliação de consultores externos, efetuou os estudos para determinação do valor justo dos ativos e dos passivos para a alocação do preço de compra. A alocação do preço de compra com base no valor justo de ativos e passivos apresenta-se abaixo (XZ S.A.; valor contábil; valor justo, em R$):\n"
         "Títulos e valores mobiliários: 150.000; 250.000\nImobilizado: 400.000; 1.000.000\nIntangível: 100.000; 2.500.000\nAtivo de direito de uso: 150.000; 150.000\nOutros ativos circulantes e não circulantes: 600.000; 600.000\nTotal do ativo: 1.400.000; 4.500.000\n"
         "Empréstimos, financiamentos e debêntures: 500.000; 500.000\nPassivo de arrendamento: 150.000; 150.000\nProvisões: 100.000; 100.000\nImposto de renda e contribuição social diferidos: 50.000; 80.000\nOutros passivos circulantes e não circulantes: 200.000; 200.000\nTotal do passivo: 1.000.000; 1.030.000\n\n"
         "Além disso, foram identificados passivos contingentes de natureza ambiental, com probabilidade possível e que não haviam sido reconhecidos pela empresa XZ S.A., no montante de R$ 1.700.000. O ágio apurado e pago foi principalmente pela expectativa de rentabilidade futura (goodwill), uma vez que a XZ S.A. é uma plataforma open banking, modular, baseada em blockchain, com soluções de integração com o Pix, em linha com o plano de negócios da WY S.A.",
         "a) Considerando-se que, para cada combinação de negócios, uma das entidades envolvidas na combinação deve ser identificada como o adquirente, apresente os atributos do CPC 36 que são utilizados para identificar o adquirente. (Valor: 3,0 pontos)\n"
         "b) Se os critérios do CPC 36 não indicarem claramente qual das entidades da combinação é o adquirente, apresente fundamentadamente três fatores que podem ser considerados nessa determinação, segundo CPC 15, quando a combinação for efetivada pela troca de participações societárias. (Valor: 3,0 pontos)\n"
         "c) Determine, no caso apresentado, o montante da mais-valia dos ativos líquidos e o do goodwill gerados na combinação de negócios entre as empresas S.A. (Valor: 4,0 pontos)",
         {"a) Atributos de controle do CPC 36 (3,0 pontos)": "Poder sobre a investida; exposição a, ou direitos sobre, retornos variáveis; capacidade de usar o poder para afetar o valor dos retornos.",
          "b) Três fatores do CPC 15 (3,0 pontos)": "Três, fundamentados, entre: direito de voto relativo na entidade combinada; existência de grande participação minoritária de capital votante; composição do conselho de administração; composição da alta administração; termos da troca de instrumentos de participação (prêmio pago).",
          "c) Mais-valia e goodwill (4,0 pontos)": "Mais-valia dos ativos líquidos de R$ 1.370.000 e goodwill de R$ 15.230.000, com o cálculo."},
         "Padrão de resposta oficial (BNDES 2024, Cesgranrio), transcrito com pequenos cortes; a íntegra está no PDF oficial:\n\n"
         "a) Os atributos são: poder sobre a investida; exposição a, ou direitos sobre, retornos variáveis decorrentes de seu envolvimento com a investida; a capacidade de utilizar seu poder sobre a investida para afetar o valor de seus retornos.\n\n"
         "b) O candidato deve apresentar fundamentadamente três dos fatores a seguir. Direito de voto relativo na entidade combinada após a combinação: normalmente, o adquirente é a entidade cujo grupo de proprietários retém ou recebe a maior parte dos direitos de voto. Existência de grande participação minoritária de capital votante, quando nenhum outro proprietário ou grupo organizado tiver participação significativa: normalmente, o adquirente é a entidade cujo único proprietário ou grupo organizado detém a maior parte do voto minoritário. Composição do conselho de administração: normalmente, o adquirente é a entidade cujos proprietários podem eleger ou destituir a maioria dos membros. Composição da alta administração: normalmente, o adquirente é a entidade cuja alta administração anterior comanda a gestão da entidade combinada. Termos da troca de instrumentos de participação: normalmente, o adquirente é a entidade que paga um prêmio sobre o valor justo da pré-combinação das ações das demais.\n\n"
         "c) O valor da mais-valia dos ativos líquidos é de R$ 1.370.000 ((R$ 4.500.000 - R$ 1.030.000 - R$ 1.700.000) - (R$ 1.400.000 - R$ 1.000.000)) e o do ágio por expectativa de rentabilidade futura é de R$ 15.230.000.",
         ITENS, "Cesgranrio - BNDES (2024) - Analista / Ciências Contábeis, Prova Discursiva, questão 4"),

    disc("contabeis_q5", "general", "Auditoria (NBC TA 705)",
         "Auditoria independente: opinião modificada (NBC TA 705)",
         "\"A cada episódio de fraude corporativa uma pergunta ecoa: para que serve a auditoria independente? [...] Pode-se confiar nas opiniões manifestadas no relatório do auditor? O relatório do auditor reflete os resultados dos procedimentos de auditoria com independência e objetividade?\" (ANDRADE, G. A. Opinião: A auditoria independente está ultrapassada? Valor Investe, acesso em 18 ago. 2024. Adaptado.)\n\n"
         "Os procedimentos de auditoria são planejados e realizados para fornecer evidências que fundamentem a formação da opinião do auditor, expressa em seu relatório. Há situações em que o relatório do auditor precisa destacar cenários desfavoráveis quanto à posição patrimonial e financeira e quanto ao desempenho de uma entidade, sendo necessário, em diversos casos, modificar a sua opinião. Isso pode ser considerado um desafio à independência do trabalho de auditoria. A despeito desse desafio, existe norma que trata da responsabilidade do auditor de emitir um relatório apropriado quando o auditor conclui que é necessária uma modificação em sua opinião sobre as demonstrações contábeis.",
         "À luz da NBC TA 705,\n"
         "a) apresente duas circunstâncias que levam o auditor a concluir pela necessidade de emissão de relatório com opinião modificada. (Valor: 4,0 pontos)\n"
         "b) apresente as definições dos tipos de modificação na opinião do auditor, com exemplo de situações que justifique cada um dos tipos. (Valor: 6,0 pontos)",
         {"a) Duas circunstâncias (4,0 pontos)": "Distorções relevantes nas demonstrações como um todo, conforme a evidência obtida; ou impossibilidade de obter evidência apropriada e suficiente para concluir que não há distorção relevante.",
          "b) Três tipos de modificação, com exemplo (6,0 pontos)": "Opinião com ressalva (relevante, mas não generalizada), opinião adversa (relevante e generalizada) e abstenção de opinião (sem evidência suficiente, com efeitos possíveis relevantes e generalizados), cada uma com exemplo."},
         "Padrão de resposta oficial (BNDES 2024, Cesgranrio), transcrito com pequenos cortes; a íntegra está no PDF oficial:\n\n"
         "a) Espera-se que o candidato se fundamente na NBC TA 705. O auditor deve modificar a opinião no seu relatório quando conclui, com base na evidência de auditoria obtida, que as demonstrações contábeis como um todo apresentam distorções relevantes; ou não consegue obter evidência de auditoria apropriada e suficiente para concluir que as demonstrações contábeis como um todo não apresentam distorções relevantes.\n\n"
         "b) Opinião com ressalva: o auditor deve expressá-la quando, tendo obtido evidência apropriada e suficiente, conclui que as distorções, individualmente ou em conjunto, são relevantes, mas não generalizadas; ou quando não é possível obter evidência apropriada e suficiente, mas conclui que os possíveis efeitos de distorções não detectadas poderiam ser relevantes, mas não generalizados. Opinião adversa: quando, tendo obtido evidência apropriada e suficiente, conclui que as distorções são relevantes e generalizadas. Abstenção de opinião: quando não consegue obter evidência apropriada e suficiente para fundamentar a opinião e conclui que os possíveis efeitos de distorções não detectadas poderiam ser relevantes e generalizados.",
         ITENS, "Cesgranrio - BNDES (2024) - Analista / Ciências Contábeis, Prova Discursiva, questão 5"),

    disc("ciber_q2", "ti", "Segurança da Informação (certificação digital)",
         "Certificado digital: verificação de integridade, autenticidade e revogação (LCR)",
         "De acordo com a Infraestrutura de Chaves Públicas Brasileira (ICP-Brasil, 2019), o certificado digital é um conjunto de dados de computador, gerados por uma Autoridade Certificadora, em observância à Recomendação Internacional ITU-T X.509, que se destina a registrar, de forma única, exclusiva e intransferível, a relação existente entre uma chave de criptografia e uma pessoa física, jurídica, máquina ou aplicação.\n\n"
         "Para determinar se um certificado digital está em condição de ser utilizado no processo de validação da assinatura digital de um signatário de um documento digital, é necessário que se realizem várias etapas de verificação. Dentre essas etapas, é fundamental verificar a integridade e autenticidade do certificado digital e a sua situação (status) de revogação.\n\n"
         "Suponha que, num certo sistema de gestão de documentos eletrônicos (GDE), o certificado digital de um signatário seja arquivado, junto com a sua assinatura digital no documento digital assinado. Sabe-se também que se encontram na base de certificados de autoridades confiáveis do GDE todos os certificados digitais que fazem parte da hierarquia de autoridades certificadoras exigida para fazer a verificação dos certificados digitais dos signatários. Todos os certificados mantidos nessa base são periodicamente verificados e considerados válidos e seguros.",
         "Nesse contexto, com relação às etapas de verificação de um certificado digital de um signatário de documentos digitais no sistema de GDE mencionado, supondo-se que o certificado digital da autoridade certificadora, emissora do certificado digital do signatário do documento digital, seja válido e esteja presente na base de autoridades confiáveis do GDE,\n"
         "a) descreva as etapas do processo de verificação da integridade e da autenticidade do certificado digital do signatário do documento digital no sistema de GDE, sabendo que o campo Algoritmo de assinatura de todos os certificados contém o valor sha256RSA. (Valor: 5,0 pontos)\n"
         "b) descreva as etapas do processo de verificação da situação (status) de revogação do certificado digital do signatário do documento digital no sistema de GDE, sabendo que o campo Pontos de Distribuição da Lista de Certificados Revogados do certificado digital do signatário contém o valor URL=http://repo.certificadora.com.br/lista.crl. (Valor: 5,0 pontos)",
         {"a) Integridade e autenticidade (5,0 pontos)": "Ler a chave pública RSA da AC emissora; decifrar com ela a assinatura do certificado do signatário, recuperando o hash SHA-256 original; calcular o hash SHA-256 corrente; comparar os dois.",
          "b) Situação de revogação (5,0 pontos)": "Ler a URL da LCR no certificado; baixar a LCR; verificar a integridade e a autenticidade da LCR com a chave pública da AC; buscar o número de série do certificado na LCR (presente = revogado)."},
         "Padrão de resposta oficial (BNDES 2024, Cesgranrio), transcrito com pequenos cortes; a íntegra está no PDF oficial:\n\n"
         "a) Processo de verificação da integridade e da autenticidade: ler a chave pública (chave criptográfica RSA) presente no certificado digital da autoridade certificadora, emissora do certificado digital do signatário do documento digital; usar a chave pública da autoridade certificadora para decriptar a assinatura digital do certificado digital do signatário, recuperando o código de verificação de integridade original (padrão de hash sha256); calcular o código de verificação de integridade corrente do certificado digital do signatário, usando o padrão de hash sha256; comparar o código original com o corrente. Se forem iguais, o certificado passará no teste de integridade e autenticidade; caso contrário, não passará.\n\n"
         "b) Processo de verificação da situação de revogação: ler o endereço URL da lista de certificados revogados (LCR) presente no campo Pontos de Distribuição da LCR do certificado digital do signatário; baixar a LCR desse endereço; verificar a integridade e a autenticidade da LCR baixada, usando a chave pública da autoridade certificadora emissora; se a verificação for positiva, buscar o número de série do certificado do signatário na LCR. Se o certificado estiver presente na LCR, a situação é REVOGADO; caso contrário, NÃO REVOGADO.",
         ITENS, "Cesgranrio - BNDES (2024) - Analista / Análise de Sistemas - Cibersegurança, Prova Discursiva, questão 2"),

    disc("ciber_q3", "ti", "Segurança da Informação (desenvolvimento seguro)",
         "Injeção de SQL em função Python: exploração e mitigação",
         "O OWASP Top 10 aponta os principais riscos de segurança encontrados em aplicações Web durante um período específico. Na publicação OWASP - 2021, a categoria de risco de injeção aparece na terceira posição do ranking, depois de vários anos na primeira posição. Mesmo assim, por causa das suas consequências nocivas para o sistema de informação, ainda é considerado um risco bastante pertinente para os dias atuais. De acordo com OWASP - 2021, \"94% dos aplicativos foram testados para alguma forma de injeção, e os 33 CWEs mapeados para esta categoria têm a segunda maior ocorrência em aplicativos\".\n\n"
         "Para minimizar os riscos de segurança da categoria de injeção, é importante adotar boas práticas de desenvolvimento de software seguro. Dentre essas práticas, é importante usar ferramentas de análise de código-fonte que possam detectar falhas de segurança antes da implantação do sistema no ambiente de produção.\n\n"
         "Durante uma bateria de testes realizada no código-fonte de um script escrito em linguagem Python, a função check_user_auth(conn, username, password) foi classificada como vulnerável ao ataque de injeção SQL. Essa função recebe como argumentos um handle de comunicação com o banco de dados (conn), um nome de usuário (username) e uma senha pessoal (password). Sabe-se que os argumentos são previamente sanitizados, o que assegura que conn sempre é válido e que username e password são strings formadas por letras maiúsculas e minúsculas, dígitos numéricos, espaço em branco e caracteres de símbolos presentes na tabela ASCII.\n\n"
         "import mysql.connector\n"
         "def check_user_auth(conn, username, password):\n"
         "    cursor = conn.cursor()\n"
         "    sql_query = \"\"\"SELECT * FROM users WHERE \"\"\"\\\n"
         "                \"\"\"username = '%s' AND password = '%s'\"\"\"%(username,password)\n"
         "    cursor.execute(sql_query)\n"
         "    user_reg = cursor.fetchall()\n"
         "    if not user_reg:\n"
         "        Auth_Boolean = False\n"
         "    else:\n"
         "        Auth_Boolean = True\n"
         "    return Auth_Boolean",
         "Com relação ao risco de segurança detectado na função check_user_auth(conn, username, password),\n"
         "a) explique por que um adversário consegue explorar a vulnerabilidade de injeção SQL nessa função quando fornece o valor ' OR '1'='1 para ambos os argumentos username e password. (Valor: 5,0 pontos)\n"
         "b) explique as alterações que devem ser realizadas na atribuição da string sql_query e na chamada do método cursor.execute() para mitigar o ataque de injeção SQL realizado com a manipulação maliciosa dos argumentos username e password dessa função. (Valor: 5,0 pontos)",
         {"a) Exploração (5,0 pontos)": "Mostrar a consulta resultante da interpolação, que a cláusula WHERE fica verdadeira para todos os registros e que user_reg não é vazio, levando Auth_Boolean a True.",
          "b) Mitigação (5,0 pontos)": "Consulta parametrizada (prepared statement): placeholders %s sem aspas e argumentos passados em tupla para cursor.execute(); ou, alternativamente, escape dos caracteres especiais sem filtrar o conjunto de caracteres válidos."},
         "Padrão de resposta oficial (BNDES 2024, Cesgranrio), transcrito com pequenos cortes; a íntegra está no PDF oficial:\n\n"
         "a) Quando um adversário fornece o valor ' OR '1'='1 para ambos os argumentos, esses valores são concatenados posicionalmente na string, resultando em SELECT * FROM users WHERE username = '' OR '1'='1' AND password = '' OR '1'='1', atribuída a sql_query. A expressão lógica da cláusula WHERE resultará em True para todos os registros da tabela users. A variável user_reg não será nula, a expressão not user_reg será False e, como consequência, Auth_Boolean receberá o valor True.\n\n"
         "b) Duas abordagens possíveis. Primeira: os argumentos não devem ser concatenados (interpolados) na string da consulta, mas operar como argumentos da consulta por prepared statement. Retiram-se as aspas simples e atribui-se sql_query = \"\"\"SELECT * FROM users WHERE username = %s AND password = %s\"\"\", passando os argumentos como tupla: cursor.execute(sql_query,(username,password)). Assim, os valores não deturpam a consulta. OU: fazer uma sanitização que adicione caracteres de ESCAPE nos valores dos argumentos, neutralizando caracteres que possam deturpar a consulta, sem limitar o conjunto de caracteres válidos (não se deve filtrar caracteres, pois isso enfraquece as senhas). Define-se uma tabela de tradução com str.maketrans para os caracteres especiais e aplica-se username.translate(escape_table) e password.translate(escape_table) na interpolação; a chamada cursor.execute(sql_query) permanece inalterada.",
         ITENS, "Cesgranrio - BNDES (2024) - Analista / Análise de Sistemas - Cibersegurança, Prova Discursiva, questão 3"),

    disc("ciber_q4", "ti", "Computação em Nuvem",
         "Nuvem pública, privada e híbrida; responsabilidade do cliente em IaaS e SaaS",
         "Os serviços de nuvem oferecem flexibilidade, confiabilidade, desempenho e eficiência na implantação e manutenção de serviços de TI nas organizações. De acordo com Gartner (2024), \"Os gastos globais dos usuários finais em serviços de nuvem pública devem crescer 20,4%, totalizando US$ 675,4 bilhões em 2024, ante US$ 561 bilhões em 2023\". Ainda segundo Gartner, \"Esse crescimento está sendo impulsionado pela IA generativa (GenAI) e pela modernização de aplicativos.\"\n\n"
         "A computação em nuvem é definida, segundo Fundamentos da Nuvem AWS (2023), como \"a entrega sob demanda de poder computacional, banco de dados, armazenamento, aplicações e outros recursos de TI por meio de uma plataforma de serviços de nuvem pela Internet com preço conforme o uso\". De acordo com a publicação \"Quais são os diferentes tipos de computação em nuvem?\" (Google, 2024), os \"três principais tipos de computação em nuvem são: nuvem pública, nuvem privada e nuvem híbrida. Nesses modelos de implantação, há quatro serviços principais: infraestrutura como serviço (IaaS), plataforma como serviço (PaaS), software como serviço (SaaS) e computação sem servidor\".",
         "Com relação à computação em nuvem,\n"
         "a) apresente as propriedades que caracterizam a nuvem pública, a nuvem privada e a nuvem híbrida. (Valor: 9,0 pontos)\n"
         "b) explique por que o cliente do serviço de IaaS tem maior responsabilidade sobre a operação de um software quando comparado com o cliente do serviço de SaaS. (Valor: 1,0 ponto)",
         {"a) Pública, privada e híbrida (9,0 pontos)": "Pública: recursos de terceiros, compartilhados com isolamento, acessíveis pela Internet. Privada: uso exclusivo de uma organização, on-premise ou dedicada em terceiros, com mais controle e custos próximos aos da TI tradicional. Híbrida: combina ambiente particular com nuvens públicas.",
          "b) IaaS x SaaS (1,0 ponto)": "No IaaS o cliente instala, configura e mantém toda a pilha de que o software depende; o provedor cuida do hardware, rede e segurança física. No SaaS o cliente só usa o software."},
         "Padrão de resposta oficial (BNDES 2024, Cesgranrio), transcrito com pequenos cortes; a íntegra está no PDF oficial:\n\n"
         "a) As nuvens públicas fornecem recursos, como computação, armazenamento, rede, ambientes de desenvolvimento e aplicativos acessíveis pela Internet, alocados de forma isolada e protegida, embora compartilhem a mesma infraestrutura de hardware e software. Pertencem a provedores terceirizados, como Google Cloud, AWS e Microsoft Azure, sendo por eles executadas. As nuvens privadas são criadas, executadas e usadas por uma única organização, normalmente na própria organização (on-premise) ou na infraestrutura de terceiros com recursos dedicados; proporcionam maior controle, personalização e segurança de dados, mas têm custos e limitações semelhantes aos ambientes de TI tradicionais. As nuvens híbridas mesclam pelo menos um ambiente de computação particular (TI tradicional ou nuvem privada) com uma ou mais nuvens públicas, aproveitando recursos de diferentes ambientes para adequar cargas de trabalho e custo.\n\n"
         "b) No IaaS, o cliente aluga uma máquina virtual e tem a responsabilidade de instalar, configurar e manter toda a infraestrutura de operação da qual o software depende, enquanto o provedor mantém apenas o hardware, a conectividade de rede e a segurança física. No SaaS, o cliente apenas usa o software contratado, e o provedor fica responsável por tudo o que é necessário para manter a operação.",
         ITENS, "Cesgranrio - BNDES (2024) - Analista / Análise de Sistemas - Cibersegurança, Prova Discursiva, questão 4"),

    disc("ciber_q5", "ti", "Segurança de Redes (negação de serviço)",
         "DDoS e DRDoS: diferença de funcionamento e fluxo TCP no ataque refletido",
         "Um ataque de negação de serviço (Denial of Service - DoS) é considerado bem-sucedido quando consegue provocar o impedimento do acesso autorizado a um recurso do sistema-alvo ou o retardamento das operações e funções do sistema-alvo. Quando um adversário lança uma ofensiva como essa visando o consumo de largura de banda, a técnica mais comumente adotada é a inundação (flooding) do enlace de rede do sistema-alvo, na qual a sobrecarga da rede é usada como uma forma de obstrução com a finalidade de causar uma interrupção.\n\n"
         "O caderno cita relatórios de 2023 e 2024 (Warburton, \"2024 DDoS Attack Trends\"; Yoachimik e Pacheco, \"DDoS threat report for 2023\") sobre o aumento dos ataques DDoS, sua comoditização e o crescimento dos ataques de camada de rede acima de 100 milhões de pacotes por segundo. Uma variante do ataque de negação de serviço distribuído é conhecida como Distributed Reflection Denial of Service (DRDoS).",
         "Com relação a esse ataque de negação de serviço,\n"
         "a) apresente a diferença entre o funcionamento do DDoS e o do DRDoS. (Valor: 7,0 pontos)\n"
         "b) explique, supondo que o DRDoS seja utilizado para fazer um ataque de inundação com o protocolo TCP (Transmission Control Protocol), qual será o fluxo de mensagens TCP trocadas entre as entidades envolvidas nesse ataque. (Valor: 3,0 pontos)",
         {"a) DDoS x DRDoS (7,0 pontos)": "No DDoS, a botnet ataca o alvo diretamente. No DRDoS, os zumbis forjam o IP do alvo e enviam tráfego a refletores não comprometidos, cujas respostas inundam o alvo.",
          "b) Fluxo TCP no DRDoS (3,0 pontos)": "Zumbis enviam SYN aos refletores com IP do alvo forjado; refletores respondem SYN/ACK ao alvo; o alvo responde RST aos refletores."},
         "Padrão de resposta oficial (BNDES 2024, Cesgranrio), transcrito com pequenos cortes; a íntegra está no PDF oficial:\n\n"
         "a) No DDoS, os zumbis escravos (botnet), sob o controle do adversário, são comandados a atacar diretamente o sistema-alvo: o fluxo malicioso é enviado diretamente para o alvo para provocar sua inundação. No DRDoS, os zumbis, em vez de atacar o alvo diretamente, iniciam um ataque indireto que engaja outros nós de rede não comprometidos, chamados refletores. Os zumbis se disfarçam como o sistema-alvo e geram um fluxo malicioso para os refletores, que, acreditando que o fluxo veio do alvo, geram um fluxo de resposta destinado ao sistema-alvo, provocando sua inundação.\n\n"
         "b) Os zumbis enviarão mensagens TCP SYN para os refletores e não receberão resposta, pois fazem spoofing do endereço IP do sistema-alvo. Os refletores enviarão mensagens TCP SYN/ACK para o sistema-alvo, acreditando que o SYN foi enviado por ele. E o sistema-alvo enviará TCP RST para os refletores em resposta aos SYN/ACK recebidos.",
         ITENS, "Cesgranrio - BNDES (2024) - Analista / Análise de Sistemas - Cibersegurança, Prova Discursiva, questão 5"),
]


def validar(d):
    for campo in ("id", "category", "subject", "banca", "title", "context", "question", "criteria", "sample_answer"):
        assert d.get(campo), f"{d.get('id')}: campo {campo} vazio"
    assert d["category"] in ("ti", "general"), d["id"]
    assert isinstance(d["criteria"], dict) and d["criteria"], d["id"]
    assert d["sample_answer"].startswith("Padrão de resposta oficial"), d["id"]


def main():
    with open(ARQ, encoding="utf-8") as f:
        banco = json.load(f)
    backup = os.path.join(BASE, f"discursivas.backup_{date.today():%Y%m%d}_antes_d1.json")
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
    print(f"Lote D1 (discursivas Cesgranrio, BNDES 2024): {len(DISCURSIVAS)} (discursivas: {len(restantes)} -> {len(novo)})")
    print(f"Backup: {os.path.basename(backup)}")


if __name__ == "__main__":
    main()
