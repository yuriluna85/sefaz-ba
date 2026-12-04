"""Fase B, lote B4: Direito, Direito Digital, Finanças Públicas e Contabilidade Pública (Cesgranrio).

Fontes (cadernos e gabaritos finais pós-recurso baixados das páginas oficiais em 01/12/2026):
- BNDES 2024, Analista / Direito (Prova 10), manhã de 13/10/2024: questões 43, 48, 49, 55, 57, 59 e 61.
  Já estavam no banco (lote piloto): 44, 51, 52, 58 e 64. Fora: direito societário, mercado de capitais,
  Banco Central, trabalho, meio ambiente e processo civil aplicado ao BNDES; e, por cautela, 56
  (alienação fiduciária: não foi possível justificar com segurança o erro da alternativa C) e 60
  (ADI 6.930: dúvida sobre o alcance da alternativa D).
- CNU 2024, provas da tarde, gabarito 1 (nível superior): bloco 2, questões 2, 13, 14, 15, 16 e 20;
  bloco 4, questão 7; bloco 6, questões 3, 17, 20 e 33; bloco 7, questão 35.

Uso: python importar_cesgranrio_lote_b4_direito.py   (idempotente)
"""
import json
import os
import shutil
import sys
from datetime import date

BASE = os.path.dirname(os.path.abspath(__file__))
ARQ = os.path.join(BASE, "questions.json")
PREFIXO = "cesg_b4_"
URL_BNDES = "https://www.bndes.gov.br/wps/portal/site/home/quem-somos/trabalhar-no-bndes/concursos-selecao-publica-2024"
URL_CNU = "https://www.gov.br/gestao/pt-br/concursonacional/caderno-de-provas-e-gabaritos"

CONST = dict(subject="Direito Constitucional", category="general", cargos=["auditor_ti", "agente"], escopo="edital_ba_2022")
ADM = dict(subject="Direito Administrativo", category="general", cargos=["auditor_ti", "agente"], escopo="edital_ba_2022")
PENAL = dict(subject="Direito Penal", category="general", cargos=["auditor_ti"], escopo="correlato")
CIVIL = dict(subject="Direito Civil", category="general", cargos=["auditor_ti"], escopo="correlato")
LGPD = dict(subject="Proteção de Dados (LGPD)", category="ti", cargos=["auditor_ti"], escopo="correlato")
MARCO = dict(subject="Direito Digital - Marco Civil da Internet", category="ti", cargos=["auditor_ti"], escopo="correlato")
GOVDIG = dict(subject="Governo Digital", category="ti", cargos=["auditor_ti"], escopo="correlato")
FINPUB = dict(subject="Finanças Públicas", category="general", cargos=["auditor_ti"], escopo="correlato")
CONTPUB = dict(subject="Contabilidade Pública", category="general", cargos=["auditor_ti"], escopo="correlato")

BLOCOS = {2: "Bloco 2 - Tecnologia, Dados e Informação", 4: "Bloco 4 - Trabalho e Saúde do Servidor",
          6: "Bloco 6 - Setores Econômicos e Regulação", 7: "Bloco 7 - Gestão Governamental e Administração Pública"}


def base_item(perfil, topic, question, options, correct, explanation, option_explanations, fundamento):
    item = {"topic": topic, "question": question, "options": options, "correct": correct,
            "explanation": explanation, "option_explanations": option_explanations, "fundamento": fundamento,
            "banca": "CESGRANRIO", "nivel": "superior", "gabarito_oficial_conferido": True,
            "gabarito_status": "definitivo", "lote": "B4"}
    item.update(perfil)
    return item


def bndes(numero, perfil, *args):
    item = base_item(perfil, *args)
    item.update(id=f"{PREFIXO}bndes2024_direito_{numero}", certame="BNDES 2024", origem=URL_BNDES,
                source=f"Cesgranrio - BNDES (2024) - Analista / Direito (Prova 10), questão {numero}")
    return item


def cnu(bloco, numero, perfil, *args):
    item = base_item(perfil, *args)
    item.update(id=f"{PREFIXO}cnu2024_b{bloco}_{numero}", certame="CNU 2024", origem=URL_CNU,
                source=f"Cesgranrio - CNU (2024) - {BLOCOS[bloco]}, prova da tarde, gabarito 1, questão {numero}")
    return item


QUESTOES = [
    # ------------------------------------------------------------------ BNDES 2024, Direito
    bndes(43, CONST, "Ordem econômica: emissão de moeda e Casa da Moeda",
          "Um partido político promoveu ação direta de inconstitucionalidade para obter a declaração de invalidade de lei federal que autorizou o Banco Central do Brasil a adquirir de fornecedores estrangeiros papel-moeda e moeda metálica, aduzindo que haveria ofensa à atividade da Casa da Moeda do Brasil, consoante normas constitucionais.\n\nO Supremo Tribunal Federal decidiu que não haveria violação da norma ao regime público de",
          {"A": "aquisição de bens", "B": "emissão de moeda", "C": "intervenção estatal", "D": "proteção às empresas", "E": "nacionalização econômica"},
          "B",
          "A Constituição reserva à União a competência para emitir moeda, exercida exclusivamente pelo Banco Central (arts. 21, VII, e 164). Emitir é pôr a moeda em circulação; fabricar o papel-moeda ou a moeda metálica é atividade material que pode ser adquirida de terceiros. Por isso, a compra de fornecedores estrangeiros não viola o regime público de emissão de moeda.",
          {"A": "A discussão constitucional não era sobre o regime de aquisição de bens, mas sobre a competência monetária da União.",
           "B": "Correta. A emissão continua com o Banco Central; a fabricação física pode ser contratada.",
           "C": "A questão não envolve intervenção do Estado no domínio econômico.",
           "D": "Proteção a empresas não é o regime constitucional em debate.",
           "E": "Não há regime constitucional de \"nacionalização econômica\" aplicável à fabricação de moeda."},
          "CF/1988, art. 21, VII, e art. 164 (competência da União para emitir moeda, exercida exclusivamente pelo BCB)"),

    bndes(48, PENAL, "Fraude com a utilização de ativos virtuais (art. 171-A do Código Penal)",
          "O advogado de um escritório especializado em Direito Penal tem ciência de que um grupo de pessoas está negociando ativos virtuais e causando prejuízo aos adquirentes que são ludibriados pelas promessas de lucros exorbitantes, fora do padrão do mercado financeiro.\n\nNos termos da Lei nº 14.478/2022, a organização, a gestão, a oferta ou a distribuição de carteiras ou a intermediação de operações que envolvam ativos virtuais, com o fim de obter vantagem ilícita, em prejuízo alheio, induzindo ou mantendo alguém em erro, mediante artifício ardil, constitui crime de",
          {"A": "desvio com a utilização de ativos virtuais", "B": "abuso com a utilização de ativos virtuais",
           "C": "fraude com a utilização de ativos virtuais", "D": "estelionato com a utilização de ativos virtuais",
           "E": "apropriação com a utilização de ativos virtuais"},
          "C",
          "A Lei nº 14.478/2022 incluiu no Código Penal o art. 171-A, cujo nome legal é \"fraude com a utilização de ativos virtuais, valores mobiliários ou ativos financeiros\".",
          {"A": "\"Desvio\" não é o nome do tipo penal criado pela lei.",
           "B": "\"Abuso\" também não é a denominação legal.",
           "C": "Correta. Art. 171-A do Código Penal: fraude com a utilização de ativos virtuais.",
           "D": "O tipo está no capítulo do estelionato e tem estrutura parecida, mas o nome legal do crime é fraude, não estelionato.",
           "E": "\"Apropriação\" remete a outro tipo penal (apropriação indébita), não ao criado pela lei."},
          "Código Penal, art. 171-A (incluído pela Lei nº 14.478/2022)"),

    bndes(49, CONST, "Terceirização: fundamentos constitucionais (STF)",
          "Uma instituição financeira formalizou diversos contratos de terceirização, visando dinamizar suas atividades, para conferir maior eficiência, aplicando as normas da Lei nº 13.429/2017.\n\nDe acordo com a interpretação adotada pelo Supremo Tribunal Federal, a terceirização das atividades-meio ou das atividades-fim de uma empresa tem amparo nos princípios constitucionais da",
          {"A": "dignidade e da soberania", "B": "organização e da especialidade", "C": "unidade e da livre empregabilidade",
           "D": "livre iniciativa e da livre concorrência", "E": "autonomia contratual e da indisponibilidade"},
          "D",
          "O STF considerou lícita a terceirização de qualquer atividade, meio ou fim, com fundamento nos princípios constitucionais da livre iniciativa e da livre concorrência (ADPF 324 e RE 958.252, Tema 725 da repercussão geral).",
          {"A": "Dignidade e soberania são fundamentos da República, mas não foram a base da decisão sobre terceirização.",
           "B": "Organização e especialidade não são princípios constitucionais invocados na decisão.",
           "C": "\"Livre empregabilidade\" não é princípio constitucional.",
           "D": "Correta. Livre iniciativa e livre concorrência (CF, arts. 1º, IV, e 170).",
           "E": "Indisponibilidade não fundamenta a terceirização; autonomia contratual não foi o par de princípios adotado."},
          "STF, ADPF 324 e RE 958.252 (Tema 725); CF/1988, arts. 1º, IV, e 170"),

    bndes(55, CIVIL, "Obrigações em moeda estrangeira no comércio exterior",
          "Uma sociedade empresária atua no comércio exterior com operações de importação e exportação realizando contratos em moeda estrangeira.\n\nNos termos da legislação em vigor no Brasil, esses contratos são considerados",
          {"A": "perfeitos", "B": "anuláveis", "C": "inexequíveis", "D": "impugnáveis", "E": "nulos de pleno direito"},
          "A",
          "A regra é o curso forçado da moeda nacional, mas a lei admite a estipulação em moeda estrangeira nos contratos referentes ao comércio exterior de bens e serviços, ao seu financiamento e às suas garantias. Esses contratos são válidos (perfeitos).",
          {"A": "Correta. Contratos de importação e exportação podem ser estipulados em moeda estrangeira.",
           "B": "Não há vício que os torne anuláveis: a estipulação é expressamente permitida.",
           "C": "São exequíveis, por expressa autorização legal.",
           "D": "Não há fundamento para impugná-los apenas pela moeda escolhida.",
           "E": "A nulidade atinge a estipulação em moeda estrangeira fora das exceções legais; o comércio exterior é uma dessas exceções."},
          "Lei nº 14.286/2021, art. 13, I (exceções ao curso forçado da moeda nacional)"),

    bndes(57, MARCO, "Remoção de conteúdo de terceiros e responsabilidade do provedor",
          "Determinada organização de ensino, que atua no setor da educação à distância e oferece cursos on-line em plataforma digital própria, passa a ter seus produtos oferecidos em um site de comércio eletrônico, sem prévia e expressa autorização. Após entrar em contato com o site intermediador de vendas onde os cursos eram irregularmente comercializados, os anúncios foram retirados. Contudo, por sucessivas vezes, novas ofertas dos mesmos cursos com outro perfil de usuário anunciante apareciam no mesmo site.\n\nNessa hipótese, com relação à responsabilidade do site de intermediação e à obrigação de excluir o conteúdo da organização de ensino da web, de acordo com o Marco Civil da Internet e sua interpretação jurisprudencial,",
          {"A": "é dever do site que publica o anúncio e sua atividade intrínseca o constante monitoramento das ofertas, com a finalidade de coibir a venda dos produtos e serviços de propriedade alheia.",
           "B": "existe a possibilidade de remoção judicial do conteúdo apontado como infringente dos direitos da organização de ensino, desde que previamente identificado, de forma clara e precisa, por meio da indicação do localizador URL, a fim de possibilitar a sua retirada da web.",
           "C": "uma vez que haja a citação no processo que busca responsabilizar o site de comércio eletrônico, com sua ciência dos documentos constantes dos autos estará configurada sua responsabilidade civil.",
           "D": "o serviço de intermediação virtual de comércio de produtos e serviços é objetivamente responsável por danos decorrentes de conteúdos produzidos por terceiros.",
           "E": "a atividade de comércio eletrônico é realizada mediante a ação de provedores, os quais não podem ser responsabilizados civilmente por danos decorrentes por conteúdo gerado por terceiro, por ausência de nexo de causalidade."},
          "B",
          "Pelo Marco Civil, o provedor de aplicações só responde por conteúdo de terceiro se, após ordem judicial específica, não o tornar indisponível. A ordem deve identificar o conteúdo de forma clara e específica, e a jurisprudência do STJ exige a indicação da URL.",
          {"A": "Não há dever de monitoramento prévio das ofertas; isso seria censura prévia, rejeitada pela jurisprudência.",
           "B": "Correta. Remoção por ordem judicial que identifique o conteúdo de forma clara e precisa, com a URL.",
           "C": "A responsabilidade nasce do descumprimento da ordem judicial específica, não da simples citação.",
           "D": "A responsabilidade do provedor por conteúdo de terceiro é subjetiva e condicionada à ordem judicial, não objetiva.",
           "E": "O provedor pode ser responsabilizado se descumprir a ordem judicial de remoção."},
          "Lei nº 12.965/2014 (Marco Civil da Internet), art. 19, caput e § 1º; jurisprudência do STJ sobre a indicação da URL"),

    bndes(59, CIVIL, "Fiança prestada sem outorga do cônjuge",
          "Uma sociedade empresária de responsabilidade limitada alugou um imóvel para ser utilizado em suas atividades. Um dos sócios dessa empresa constou na condição de fiador no contrato de locação. A partir de determinado momento, na vigência do contrato, a empresa locatária deixou de pagar os aluguéis. Diante disso, o locador ajuizou execução contra a devedora. Na execução foram penhorados bens do sócio que figurava como fiador. A esposa desse sócio, com quem é casada no regime de comunhão parcial de bens, apresentou embargos de terceiro requerendo a nulidade do contrato firmado por seu marido, com o desbloqueio da penhora de seus bens, sob o argumento de que ela não concedeu outorga uxória em relação ao contrato de locação.\n\nA partir da situação apresentada, verifica-se que",
          {"A": "o sócio prestou a fiança na condição de empresário e, portanto, pode praticar todos os atos de disposição e de administração necessários ao desempenho de sua atividade profissional.",
           "B": "o sócio responde pessoalmente pela dívida, sendo a ele permitido prestar fiança livremente e afetar o patrimônio do casal, em sua totalidade, em decorrência do regime legal de bens apresentado pós-matrimônio.",
           "C": "a outorga do cônjuge para prestar fiança é necessária, sendo indiferente o fato de o fiador prestá-la na condição de empresário, considerando a necessidade de proteção da segurança econômica familiar.",
           "D": "a outorga do cônjuge é necessária tendo em vista o dinamismo das relações comerciais, fato que aumenta sobremaneira o risco de perdas patrimoniais para o sócio e indiretamente para seu cônjuge.",
           "E": "a outorga do cônjuge é dispensável, uma vez que tal imposição alcança apenas o regime da comunhão total de bens, na hipótese de alienação de patrimônio imobiliário, estando o sócio autorizado a praticar todos os demais atos de disposição."},
          "C",
          "Salvo no regime de separação absoluta, nenhum cônjuge pode prestar fiança sem autorização do outro. Sócio de sociedade limitada não é empresário individual, e a fiança é ato pessoal dele, não da sociedade; a exigência protege a segurança econômica da família. A fiança sem outorga é ineficaz.",
          {"A": "Quem é empresário é a sociedade, não o sócio; e a dispensa de outorga para o empresário casado alcança só a alienação ou o ônus de imóveis da empresa, não a fiança.",
           "B": "O regime de comunhão parcial não autoriza fiança sem a outorga do cônjuge.",
           "C": "Correta. A outorga é necessária, mesmo que o fiador atue no meio empresarial, para proteger o patrimônio familiar.",
           "D": "A conclusão (outorga necessária) está certa, mas o fundamento não é o dinamismo das relações comerciais, e sim a proteção da família.",
           "E": "A exigência vale para todos os regimes, exceto o da separação absoluta, e alcança a fiança, não só a alienação de imóveis."},
          "Código Civil, arts. 978 e 1.647, III; Súmula 332 do STJ"),

    bndes(61, CONST, "Iniciativa parlamentar de lei que cria despesa (Tema 917 do STF)",
          "Em determinado estado da Federação, foi promulgada lei que concedeu a distribuição gratuita de protetores solares aos portadores de câncer de pele de baixa renda. O governador desse estado ingressa com ação própria para discutir a constitucionalidade da lei, que cria despesa pública à revelia do chefe do Poder Executivo.\n\nConsiderando-se que a referida lei foi de iniciativa do Poder Legislativo, verifica-se que essa lei",
          {"A": "é inconstitucional por usurpar função própria do chefe do Executivo, que é o único ordenador das despesas públicas.",
           "B": "é inconstitucional, porque cria discriminação entre portadores de câncer de pele, doença grave, que não permite firmar distinção entre os enfermos com ou sem recursos para o atendimento pelo SUS.",
           "C": "é compatível com a Constituição Federal de 1988, uma vez que não trata da estrutura do Executivo, ou da atribuição de seus órgãos, nem do regime jurídico de servidores públicos.",
           "D": "é compatível com a Constituição Federal de 1988, por se tratar de despesa criada em sintonia com o direito constitucional à saúde, a ser implementado, prioritariamente, pelo Legislativo.",
           "E": "padece de vício de inconstitucionalidade formal, já que, para ordenar despesas a serem assumidas pelo Estado, a iniciativa da lei deveria ser do Executivo e não do Parlamento."},
          "C",
          "Segundo o STF (Tema 917 da repercussão geral), não usurpa a iniciativa privativa do chefe do Executivo a lei que, embora crie despesa, não trata da estrutura ou da atribuição de seus órgãos nem do regime jurídico de servidores. As hipóteses de iniciativa reservada são taxativas.",
          {"A": "Criar despesa, por si só, não é matéria de iniciativa privativa do Executivo.",
           "B": "Distinguir por renda na distribuição gratuita não é discriminação inconstitucional; atende à seletividade de política pública.",
           "C": "Correta. A lei não trata de estrutura, atribuições de órgãos ou regime de servidores (Tema 917).",
           "D": "A conclusão está certa, mas o fundamento não: a implementação do direito à saúde não cabe prioritariamente ao Legislativo.",
           "E": "Não há vício formal: a criação de despesa não está entre as matérias de iniciativa reservada."},
          "STF, ARE 878.911 (Tema 917); CF/1988, art. 61, § 1º, II"),

    # ------------------------------------------------------------------ CNU 2024
    cnu(2, 2, FINPUB, "LRF: transparência e sanção por descumprimento",
        "As diretrizes básicas para divulgação dos instrumentos de transparência fiscal foram definidas há mais de 20 anos no Brasil pela Lei Complementar nº 101, de 4 de maio de 2000. Atualizações mais recentes dessa normativa acrescentaram a obrigatoriedade de os entes federativos disponibilizarem, em meio eletrônico de amplo acesso público, suas informações e dados contábeis, orçamentários e fiscais conforme periodicidade, formato e sistema estabelecidos pelo órgão central de contabilidade da União.\n\nCaso um ente não observe esse requisito legal, e até que a situação seja regularizada, o referido ente estará impedido de",
        {"A": "receber transferências voluntárias.", "B": "receber garantias em instrumentos de dívida.",
         "C": "aumentar despesa com pessoal, exceto nas áreas de educação e saúde.",
         "D": "aplicar recursos de transferências constitucionais em despesas correntes.",
         "E": "contratar operações de crédito, exceto para o pagamento de restos a pagar."},
        "A",
        "O descumprimento do dever de disponibilizar as informações contábeis, orçamentárias e fiscais no padrão do órgão central de contabilidade da União impede o ente, até a regularização, de receber transferências voluntárias e de contratar operações de crédito, exceto as destinadas ao refinanciamento do principal atualizado da dívida mobiliária.",
        {"A": "Correta. O ente fica impedido de receber transferências voluntárias até regularizar a situação.",
         "B": "A sanção prevista não é a vedação de receber garantias.",
         "C": "Vedação de aumento de despesa com pessoal é sanção ligada ao limite de gastos com pessoal, não à transparência.",
         "D": "Não existe essa vedação para as transferências constitucionais.",
         "E": "A vedação de operações de crédito existe, mas a exceção é o refinanciamento do principal da dívida mobiliária, não o pagamento de restos a pagar."},
        "LC nº 101/2000 (LRF), art. 48, § 2º, e art. 51, § 2º"),

    cnu(2, 13, GOVDIG, "Decreto nº 10.332/2020: competências da Secretaria de Governo Digital",
        "Considerando-se as normas do Decreto nº 10.332/2020, compete à Secretaria de Governo Digital da Secretaria Especial de Desburocratização, Gestão e Governo Digital do Ministério da Economia trabalhar para",
        {"A": "apresentar os dados da Secretaria Executiva ou da unidade equivalente.",
         "B": "aprovar os planos de transformação digital dos órgãos e das entidades envolvidas.",
         "C": "atualizar o Governo Federal para torná-lo mais acessível à população e mais eficiente em prover os dados simples.",
         "D": "reestruturar, gerenciar, atualizar e monitorar a execução das modernas estratégias digitais para os órgãos da Administração Pública direta.",
         "E": "reelaborar as unidades competentes dos órgãos e das entidades ligadas à governança digital, para atuarem em estratégias digitais atualizadas."},
        "B",
        "O Decreto nº 10.332/2020, que instituiu a Estratégia de Governo Digital 2020-2022, atribuiu à Secretaria de Governo Digital, entre outras competências, aprovar os planos de transformação digital dos órgãos e entidades. As demais alternativas não reproduzem competências previstas no decreto.",
        {"A": "Apresentar dados de Secretaria Executiva não é competência atribuída à Secretaria de Governo Digital.",
         "B": "Correta. Aprovar os planos de transformação digital dos órgãos e entidades.",
         "C": "Formulação genérica que não corresponde a competência prevista no decreto.",
         "D": "O decreto não atribui à Secretaria a reestruturação e a gestão das estratégias digitais dos órgãos.",
         "E": "Reorganizar unidades de outros órgãos não é competência da Secretaria."},
        "Decreto nº 10.332/2020 (Estratégia de Governo Digital 2020-2022)"),

    cnu(2, 14, MARCO, "Marco Civil da Internet: princípios",
        "O dirigente de determinado órgão estadual foi designado para organizar as normas de utilização da internet no estado onde exerce suas funções. Para atingir seu objetivo, formata projeto piloto no qual inclui diversas normas de convivência.\n\nNos termos da Lei nº 12.965/2014, a disciplina do uso da internet no Brasil tem, dentre outros, o seguinte princípio:",
        {"A": "liberdade vigiada", "B": "soberania participativa", "C": "proteção da privacidade",
         "D": "regulação por agência", "E": "planos coletivos"},
        "C",
        "Entre os princípios do uso da internet no Brasil estão a liberdade de expressão, a proteção da privacidade, a proteção dos dados pessoais, a neutralidade de rede e a preservação da estabilidade, segurança e funcionalidade da rede.",
        {"A": "\"Liberdade vigiada\" não é princípio do Marco Civil; a lei garante a liberdade de expressão.",
         "B": "\"Soberania participativa\" não consta da lei.",
         "C": "Correta. Art. 3º, II: proteção da privacidade.",
         "D": "A lei não prevê regulação por agência como princípio.",
         "E": "\"Planos coletivos\" não é princípio da lei."},
        "Lei nº 12.965/2014, art. 3º"),

    cnu(2, 15, GOVDIG, "Estratégia Nacional de Governo Digital: Política de Dados Abertos",
        "O Secretário Municipal de Inovação de determinado município busca elementos para modernizar os serviços prestados aos cidadãos. Ao realizar consulta a diversos órgãos, verifica a existência de complexo rol de normas sobre o tema no âmbito federal.\n\nNos termos do Decreto nº 11.260/2022, na elaboração da Estratégia Nacional de Governo Digital serão observados, dentre outros itens, a Política de Dados",
        {"A": "Compartilhados", "B": "Relevantes", "C": "Solidários", "D": "Populares", "E": "Abertos"},
        "E",
        "A elaboração da Estratégia Nacional de Governo Digital observa, entre outros instrumentos, a Política de Dados Abertos do Poder Executivo federal.",
        {"A": "Compartilhamento de dados tem disciplina própria, mas a política citada é a de Dados Abertos.",
         "B": "Não existe \"Política de Dados Relevantes\".",
         "C": "Não existe \"Política de Dados Solidários\".",
         "D": "Não existe \"Política de Dados Populares\".",
         "E": "Correta. Política de Dados Abertos."},
        "Decreto nº 11.260/2022; Política de Dados Abertos do Poder Executivo federal"),

    cnu(2, 16, MARCO, "Marco Civil: estabilidade, segurança e funcionalidade da rede",
        "Determinado professor procura o diretor da escola onde exerce o magistério e questiona sobre a utilização da internet no local e sobre a possibilidade de aquisição de equipamentos modernos para melhorar a comunicação e o ensino.\n\nDe acordo com a Lei nº 12.965/2014, a disciplina do uso da internet no Brasil tem, dentre outros, os princípios de preservação da estabilidade, segurança e funcionalidade da rede, por meio de medidas técnicas compatíveis com os padrões",
        {"A": "locais", "B": "tradicionais", "C": "ecossociais", "D": "internacionais", "E": "governamentais"},
        "D",
        "O Marco Civil prevê a preservação da estabilidade, segurança e funcionalidade da rede por medidas técnicas compatíveis com os padrões internacionais e pelo estímulo ao uso de boas práticas.",
        {"A": "A lei fala em padrões internacionais, não locais.",
         "B": "A lei não menciona padrões tradicionais.",
         "C": "A lei não menciona padrões ecossociais.",
         "D": "Correta. Art. 3º, V: padrões internacionais.",
         "E": "A lei não remete a padrões governamentais."},
        "Lei nº 12.965/2014, art. 3º, V"),

    cnu(2, 20, GOVDIG, "Governança digital: Comitê de Governança Digital",
        "O servidor público F, após aprovação em processo seletivo interno, foi designado para integrar grupo de trabalho para estabelecer modificações nos vários órgãos estatais para melhorar a eficiência na prestação dos serviços, já que havia várias queixas de demora, causando prejuízos aos administrados.\n\nÀ luz dos termos do Decreto nº 10.332/2020, um dos itens para organizar o serviço público consiste na instituição de",
        {"A": "Comitê de Governança Digital", "B": "Conselho de Fiscalização Popular", "C": "Comissão de Suporte Conjuntural",
         "D": "Convenção Regional Modernizadora", "E": "Congregação de Cidadãos Participantes"},
        "A",
        "O Decreto nº 10.332/2020 determina que os órgãos e entidades instituam Comitê de Governança Digital, para deliberar sobre os assuntos de governo digital e de tecnologia da informação.",
        {"A": "Correta. Instituição de Comitê de Governança Digital nos órgãos e entidades.",
         "B": "O decreto não cria conselho de fiscalização popular.",
         "C": "Não há \"Comissão de Suporte Conjuntural\" no decreto.",
         "D": "Não há \"Convenção Regional Modernizadora\" no decreto.",
         "E": "Não há \"Congregação de Cidadãos Participantes\" no decreto."},
        "Decreto nº 10.332/2020 (Comitê de Governança Digital)"),

    cnu(4, 7, ADM, "Lei de Acesso à Informação: informações passíveis de acesso",
        "Pode-se dizer que, desde 2011, as práticas de transparência da administração pública evoluíram \"do que está divulgado\" pelos órgãos e entidades para o \"direito a acessar o que não está divulgado\". A Lei de Acesso à Informação abriu espaço para a transparência passiva, estabelecendo diretrizes que rompem com a cultura do sigilo e permitem identificar informações passíveis de acesso público. Nesse contexto, considere os itens a seguir:\n\nI - documentos e informações relacionados a candidatos aprovados em seleções para o provimento de cargos públicos.\nII - informações referentes a valores de benefícios pagos e identificação de beneficiários de programas sociais.\nIII - informações relativas à instrução de processos administrativos disciplinares de servidores em fase conclusiva.\nIV - registros de entrada e saída de pessoas em órgãos públicos do Poder Executivo Federal.\n\nRessalvadas as hipóteses legais de sigilo, bem como as normas de privacidade de dados pessoais, são passíveis de acesso público SOMENTE os itens:",
        {"A": "I e III", "B": "I e IV", "C": "II e III", "D": "I, II e IV", "E": "II, III e IV"},
        "D",
        "A publicidade é a regra. São de acesso público informações sobre aprovados em seleções públicas, sobre valores e beneficiários de programas sociais e os registros de entrada e saída em órgãos do Executivo federal, ressalvados sigilos legais e dados pessoais protegidos. Já a instrução do processo administrativo disciplinar é de acesso restrito até a decisão final, para proteger a apuração e o investigado.",
        {"A": "III não é de acesso público: o PAD em instrução tem acesso restrito até a decisão.",
         "B": "Falta o item II, também de acesso público.",
         "C": "Inclui III e deixa de fora I e IV.",
         "D": "Correta. I, II e IV são de acesso público; III tem acesso restrito enquanto não houver decisão.",
         "E": "Inclui III e deixa de fora I."},
        "Lei nº 12.527/2011 (LAI); Decreto nº 7.724/2012; entendimentos da CGU sobre acesso a informações"),

    cnu(6, 3, LGPD, "LGPD: relatório de impacto à proteção de dados pessoais",
        "A Lei Geral de Proteção de Dados Pessoais (LGPD) dispõe sobre a elaboração de relatório de impacto à proteção de dados pessoais. Trata-se de um documento com descrição dos processos de tratamento de dados pessoais que podem gerar riscos às liberdades civis e aos direitos fundamentais, bem como medidas, salvaguardas e mecanismos de mitigação de risco.\n\nNos termos da LGPD, a elaboração do relatório de impacto à proteção de dados pessoais",
        {"A": "deve ser requerida pelos titulares de dados tratados por uma entidade.",
         "B": "é uma responsabilidade do encarregado de dados.",
         "C": "é obrigatória quando houver tratamento de dados pessoais sensíveis.",
         "D": "é obrigatória após a ocorrência de incidente de segurança envolvendo dados pessoais.",
         "E": "pode ser determinada ao controlador pela autoridade nacional de proteção de dados."},
        "E",
        "A autoridade nacional pode determinar ao controlador que elabore relatório de impacto à proteção de dados pessoais, inclusive de dados sensíveis, referente às suas operações de tratamento.",
        {"A": "A lei não condiciona o relatório a requerimento dos titulares.",
         "B": "O relatório é elaborado pelo controlador; o encarregado orienta e atua como canal de comunicação.",
         "C": "A lei não torna o relatório automaticamente obrigatório para todo tratamento de dados sensíveis; prevê que a autoridade pode determiná-lo.",
         "D": "Incidente de segurança gera dever de comunicação à autoridade e ao titular, não obrigação legal automática de relatório de impacto.",
         "E": "Correta. Art. 38: a autoridade nacional poderá determinar ao controlador a elaboração do relatório."},
        "Lei nº 13.709/2018 (LGPD), arts. 5º, XVII, 38 e 41"),

    cnu(6, 17, ADM, "Concessões de serviço público: hipóteses de extinção",
        "A Lei nº 8.987, de 13 de fevereiro de 1995, dispõe sobre o regime de concessão e permissão da prestação de serviços públicos previsto no art. 175 da Constituição Federal de 1988 e dá outras providências.\n\nO capítulo X lista as possíveis modalidades de extinção da concessão, que pode se dar por",
        {"A": "fusão ou falência", "B": "concordata ou falência", "C": "encampação ou intervenção",
         "D": "caducidade ou anulação", "E": "falecimento ou incapacidade do titular, no caso de empresa individual ou intervenção"},
        "D",
        "Extingue-se a concessão por advento do termo contratual, encampação, caducidade, rescisão, anulação e falência ou extinção da empresa concessionária e falecimento ou incapacidade do titular, no caso de empresa individual.",
        {"A": "Fusão não está entre as hipóteses de extinção.",
         "B": "Concordata não está entre as hipóteses (a falência está).",
         "C": "Encampação extingue, mas a intervenção é medida de controle que não extingue a concessão.",
         "D": "Correta. Caducidade e anulação são hipóteses de extinção.",
         "E": "Falecimento ou incapacidade do titular extingue, mas a intervenção não."},
        "Lei nº 8.987/1995, arts. 32 a 39"),

    cnu(6, 20, ADM, "Consórcios públicos (Lei nº 11.107/2005)",
        "Dentre os instrumentos de desenvolvimento de políticas públicas estão os consórcios. A Lei nº 11.107, de 6 de abril de 2005, dispõe sobre normas gerais de contratação de consórcios públicos e dá outras providências.\n\nSegundo essa lei, o consórcio público",
        {"A": "poderá, para o cumprimento de seus objetivos, ser contratado pela administração direta ou indireta dos entes da Federação consorciados, tão somente por licitação.",
         "B": "poderá ter fins econômicos e lucrativos.",
         "C": "tem seu escopo de atuação limitado às áreas de governo: saúde, educação, segurança e infraestrutura.",
         "D": "recebe recursos financeiros e patrimônio por contrato de rateio celebrado entre os entes instituidores.",
         "E": "dispensa a necessidade de ter personalidade jurídica."},
        "D",
        "Os entes consorciados só entregam recursos ao consórcio público mediante contrato de rateio.",
        {"A": "A lei permite que o consórcio seja contratado pela administração dos entes consorciados com dispensa de licitação.",
         "B": "O consórcio público não tem fins econômicos.",
         "C": "Os objetivos são definidos pelos entes, sem a limitação a essas quatro áreas.",
         "D": "Correta. Art. 8º: os recursos são entregues mediante contrato de rateio.",
         "E": "O consórcio público tem personalidade jurídica, de direito público (associação pública) ou privado."},
        "Lei nº 11.107/2005, arts. 1º, § 1º, 2º, § 1º, III, e 8º"),

    cnu(6, 33, FINPUB, "Planejamento e execução da despesa: LDO, LOA e meta de resultado primário",
        "Considere o texto a seguir, que apresenta alguns dados relativos ao PLOA da União para 2024.\n\n\"O Projeto da Lei Orçamentária (PLOA) de 2024 previa despesas de R$ 5,5 trilhões, mas a maior parte é para o refinanciamento da dívida pública. O salário mínimo previsto no texto foi de R$ 1.421,00, mas o valor deve ficar menor em função da variação do INPC. Isso porque a regra de reajuste do mínimo prevê a correção pelo INPC mais a variação do PIB do ano anterior. Se o INPC cai, o reajuste também é menor. O relator do PLOA acolheu 7.900 emendas parlamentares individuais, de bancadas estaduais e de comissões no valor de R$ 53 bilhões. As despesas primárias do governo têm o limite de R$ 2 trilhões por causa do novo regime fiscal. A meta fiscal é de zerar o déficit público. A meta é considerada cumprida se ficar acima ou abaixo de zero em R$ 28,8 bilhões. Destaca-se que o orçamento do Ministério do Turismo aumentou mais de oito vezes e o do Esporte, mais de 4 vezes. Isso porque eles concentram emendas parlamentares. Já o Ministério da Educação terá R$ 112,5 bilhões e o da Saúde, R$ 218,3 bilhões, o que, segundo o relator do PLOA, atende os pisos constitucionais para essas áreas.\"\n(CONGRESSO NACIONAL. Agência Câmara de Notícias, 2024. Adaptado.)\n\nÀ luz do texto e dos conceitos e regras das etapas que abrangem o planejamento e a execução das despesas públicas, constata-se que",
        {"A": "as despesas fixadas no orçamento são alteradas em geral por emendas parlamentares, ao longo do exercício.",
         "B": "despesas individualmente fixadas na LOA devem ser ajustadas pela inflação mais a variação do PIB do ano anterior.",
         "C": "despesas programadas para o refinanciamento da dívida pública não são passíveis de ajustes.",
         "D": "despesas sujeitas a valor mínimo de aplicação não devem ser objeto de emendas parlamentares.",
         "E": "enquanto a meta de resultado primário é definida na LDO, as despesas primárias são especificadas na LOA."},
        "E",
        "A LDO traz o Anexo de Metas Fiscais, com a meta de resultado primário; a LOA fixa as despesas, inclusive as primárias, dentro dos limites do regime fiscal.",
        {"A": "Emendas parlamentares alteram o projeto de lei durante a tramitação; ao longo do exercício, o orçamento muda por créditos adicionais.",
         "B": "A regra de INPC mais PIB citada no texto é a do reajuste do salário mínimo, não um ajuste obrigatório de cada despesa da LOA.",
         "C": "Despesas com refinanciamento da dívida também podem ser ajustadas, por créditos adicionais ou remanejamentos autorizados.",
         "D": "Áreas com piso constitucional podem receber emendas; o que se exige é que o mínimo seja respeitado.",
         "E": "Correta. Meta de primário na LDO; despesas primárias fixadas na LOA."},
        "CF/1988, art. 165, §§ 2º e 8º; LRF, art. 4º, § 1º (Anexo de Metas Fiscais)"),

    cnu(7, 35, CONTPUB, "Classificação da receita orçamentária por categoria econômica",
        "Em uma entidade do setor público, as receitas com impostos e as receitas com a alienação de bens são classificadas, respectivamente, como",
        {"A": "correntes e correntes", "B": "correntes e de capital", "C": "de capital e de capital",
         "D": "de capital e correntes", "E": "de capital e patrimonial"},
        "B",
        "Impostos são receita tributária, espécie de receita corrente. A alienação de bens é receita de capital, porque converte patrimônio em dinheiro.",
        {"A": "A alienação de bens é receita de capital, não corrente.",
         "B": "Correta. Impostos: receita corrente (tributária). Alienação de bens: receita de capital.",
         "C": "Impostos são receita corrente.",
         "D": "Inverte as categorias.",
         "E": "Impostos são receita corrente; \"patrimonial\" é origem de receita corrente, não categoria para a alienação de bens."},
        "Lei nº 4.320/1964, art. 11, §§ 1º e 2º; MCASP (classificação da receita por categoria econômica)"),
]


def validar(item):
    letras = sorted(item["options"])
    assert letras == ["A", "B", "C", "D", "E"], f"{item['id']}: alternativas {letras}"
    assert item["correct"] in item["options"]
    assert sorted(item["option_explanations"]) == letras, f"{item['id']}: justificativas incompletas"
    assert item["option_explanations"][item["correct"]].startswith("Correta"), f"{item['id']}: justificativa do gabarito"
    for letra, texto in item["option_explanations"].items():
        if letra != item["correct"]:
            assert not texto.startswith("Correta"), f"{item['id']}: alternativa {letra} marcada como correta"


def conferir_gabarito_oficial():
    pasta = os.path.join(BASE, "dados", "cesgranrio_provas")
    sys.path.insert(0, pasta)
    from analise_gabaritos_cesgranrio import segmentos_bndes
    segs, _ = segmentos_bndes()
    assert segs[10]["nome"].startswith("Prova 10")
    bndes_of = {36 + i: r for i, r in enumerate(segs[10]["respostas"])}
    unicos = json.load(open(os.path.join(pasta, "cnu2024_cadernos_unicos.json"), encoding="utf-8"))

    def gab_cnu(bloco):
        g = [c for c in unicos if c["turno"] == "tarde" and f"BLOCO {bloco} " in c["titulo"] + " " and "GABARITO 1" in c["titulo"]]
        assert len(g) == 1, (bloco, len(g))
        return {int(k): v for k, v in g[0]["respostas"].items()}

    cnu_of = {b: gab_cnu(b) for b in BLOCOS}
    for item in QUESTOES:
        resto = item["id"][len(PREFIXO):]
        n = int(resto.rsplit("_", 1)[1])
        if resto.startswith("bndes2024"):
            oficial = bndes_of[n]
        else:
            oficial = cnu_of[int(resto.split("_")[1][1:])][n]
        assert oficial == item["correct"], f"{item['id']}: {item['correct']} x oficial {oficial}"


def main():
    with open(ARQ, encoding="utf-8") as f:
        banco = json.load(f)
    backup = os.path.join(BASE, f"questions.backup_{date.today():%Y%m%d}_antes_lote_b4.json")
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
    print(f"Lote B4 (Direito e afins, BNDES e CNU 2024): {len(QUESTOES)} questões (banco: {len(restantes)} -> {len(banco_novo)})")
    print(f"Backup: {os.path.basename(backup)}")


if __name__ == "__main__":
    main()
