"""Fase B, lote B2b: Língua Portuguesa da Cesgranrio no CNU 2024 (bloco 8, nível intermediário).

Decisão de Yuri (01/12/2026): aceitar o Português do CNU 2024, bloco 8, como questão correlata, porque o
Português real de nível superior da banca em fonte oficial aberta se esgotou no BNDES 2024. Todas as
questões levam nivel = "intermediário" e escopo = "correlato".

Fonte: Concurso Público Nacional Unificado, Edital nº 08/2024, bloco 8 (nível intermediário), prova da
manhã de 18/08/2024, caderno do gabarito 1 (versão 1). Caderno e gabaritos finais (após recursos)
baixados de gov.br/gestao/pt-br/concursonacional em 01/12/2026. Os termos em negrito no caderno foram
identificados pela fonte do PDF (Arial-BoldMT) e vão em maiúsculas, com aviso no enunciado. O texto-base
(artigo do Ipea) entra só pelos trechos de que cada questão precisa, citados literalmente.

Uso: python importar_cesgranrio_lote_b2b_portugues_cnu.py   (idempotente)
"""
import json
import os
import shutil
from datetime import date

BASE = os.path.dirname(os.path.abspath(__file__))
ARQ = os.path.join(BASE, "questions.json")
PREFIXO = "cesg_b2b_cnu2024_b8_"
URL_PAGINA = "https://www.gov.br/gestao/pt-br/concursonacional/caderno-de-provas-e-gabaritos"
PERFIL = dict(subject="Língua Portuguesa", category="general", cargos=["auditor_ti", "agente"], escopo="correlato")
REF = ("\"A ciência e a tecnologia como estratégias de desenvolvimento\", Ipea, disponível em "
       "https://www.ipea.gov.br/cts/ (adaptado no caderno da prova)")
NEGRITO = "(Termo em negrito no caderno original; aqui em maiúsculas.)"


def ctx(trechos):
    return f"Texto-base: {REF}\nTrechos:\n{trechos}\n\n"


def q(numero, topic, question, options, correct, explanation, option_explanations, fundamento):
    return {
        "id": f"{PREFIXO}{numero}",
        "topic": topic,
        "source": f"Cesgranrio - CNU (2024) - Bloco 8, nível intermediário, Língua Portuguesa, gabarito 1, questão {numero}",
        "question": question,
        "options": options,
        "correct": correct,
        "explanation": explanation,
        "option_explanations": option_explanations,
        "fundamento": fundamento,
        "banca": "CESGRANRIO",
        "certame": "CNU 2024",
        "nivel": "intermediário",
        "gabarito_oficial_conferido": True,
        "gabarito_status": "definitivo",
        "origem": URL_PAGINA,
        "lote": "B2b",
        **PERFIL,
    }


P1 = "§1: \"Um dos principais motores do avanço da ciência é a curiosidade humana, descompromissada de resultados concretos e livre de qualquer tipo de tutela ou orientação.\""
P3 = "§3: \"Além da curiosidade humana, outro motor importantíssimo do avanço científico é a solução de problemas que afligem a humanidade.\""
P4 = ("§4: \"Apesar dos seus feitos extraordinários, a ciência e, principalmente, os investimentos públicos em ciência e tecnologia parecem enfrentar uma crise de legitimação social no mundo todo. Recentemente, Tim Nichols [...] anunciou que seu livro The Death of Expertise [...] aborda a descrença do cidadão comum no conhecimento técnico e científico [...]\"")
P5 = ("§5: \"A despeito de a qualidade de vida de todos ter melhorado nos últimos séculos, em grande medida graças ao avanço científico e tecnológico, a desigualdade vem aumentando no período mais recente. Esse é um problema mundial, mas é mais agudo em países em desenvolvimento, como o Brasil, onde ainda abundam problemas crônicos do subdesenvolvimento [...]. É, portanto, nessa sociedade desigual, repleta de problemas, que a atividade científica e tecnológica precisa se desenvolver e se legitimar.\"")

QUESTOES = [
    q(1, "Interpretação: fatores que impulsionam a ciência",
      ctx(P1 + "\n" + P3) + "No desenvolvimento argumentativo do texto, os aspectos apontados como fomentadores do desenvolvimento científico e tecnológico são a",
      {"A": "busca de melhor qualidade de vida e a incredulidade intelectual",
       "B": "crise de legitimação social e os investimentos públicos em ciência",
       "C": "curiosidade e a busca de solução dos problemas da humanidade",
       "D": "desigualdade e a desconfiança do cidadão comum no conhecimento científico",
       "E": "sabedoria dos pesquisadores e a utilização de métodos inovadores"},
      "C",
      "O texto nomeia dois \"motores\" do avanço científico: a curiosidade humana (§1) e a solução de problemas que afligem a humanidade (§3).",
      {"A": "A incredulidade (descrença) aparece como obstáculo, não como motor da ciência.",
       "B": "A crise de legitimação é um problema enfrentado pela ciência, não um fator que a impulsiona.",
       "C": "Correta. Curiosidade (§1) e solução de problemas da humanidade (§3) são os dois motores apontados.",
       "D": "Desigualdade e desconfiança são desafios do contexto, não fomentadores.",
       "E": "O texto não aponta a sabedoria dos pesquisadores nem métodos inovadores como motores."},
      "Compreensão: identificação de ideias principais"),

    q(2, "Recursos argumentativos",
      f"Texto-base: {REF}\nO texto percorre os feitos da ciência (do domínio do fogo à ciência da informação), seus motores (curiosidade e solução de problemas), a crise de legitimação social e a desigualdade, e termina com perguntas sobre a relação entre ciência, tecnologia e sociedade.\n\n"
      "O principal recurso argumentativo utilizado no texto para defender a importância da ciência e da tecnologia como estratégias de desenvolvimento é a",
      {"A": "citação de depoimentos de pesquisadores e estudiosos sobre a produção científica atual.",
       "B": "descrição de iniciativas para o atendimento às necessidades econômicas da população brasileira.",
       "C": "enumeração de benefícios do avanço científico e tecnológico para a humanidade.",
       "D": "utilização de vocabulário técnico como garantia de maior confiabilidade acadêmica.",
       "E": "referência aos movimentos negacionistas como frutos da baixa legitimação social da ciência na atualidade."},
      "C",
      "Para sustentar a importância da ciência, o autor enumera seus benefícios: domínio do fogo, domesticação de animais, agricultura e indústria, melhora da qualidade de vida, redução da mortalidade e aumento da longevidade.",
      {"A": "Há uma só referência a pesquisador (Tim Nichols), e ela trata da descrença na ciência, não da produção científica.",
       "B": "O texto não descreve iniciativas para necessidades econômicas da população brasileira.",
       "C": "Correta. A enumeração de benefícios é o recurso central da defesa.",
       "D": "A linguagem é acessível; não há uso de vocabulário técnico como estratégia.",
       "E": "Os movimentos negacionistas ilustram a crise de legitimação; não são o recurso que defende a importância da ciência."},
      "Argumentação: tipos de argumento (exemplificação, enumeração, autoridade)"),

    q(3, "Organização temática e progressão do texto",
      ctx(P4 + "\n" + P5) + "Na organização temática do texto, depois da referência à descrença do cidadão comum em relação ao conhecimento técnico e científico, desenvolve-se a ideia de que a(o)",
      {"A": "criação de mais canais de comunicação e de melhores meios de transporte nos permite trabalhar menos e ter mais tempo para o lazer.",
       "B": "desigualdade social vem aumentando em países em desenvolvimento, apesar do avanço científico e tecnológico.",
       "C": "redução da mortalidade por doenças infecciosas tem como consequência o aumento da longevidade dos seres humanos.",
       "D": "empreendimento científico e tecnológico do ser humano é responsável por realizações, como o domínio do fogo.",
       "E": "surgimento da agricultura e da indústria modernas é fruto do desenvolvimento científico e tecnológico da humanidade."},
      "B",
      "A descrença do cidadão comum é tratada no §4; o §5, que vem em seguida, desenvolve o aumento da desigualdade, mais aguda nos países em desenvolvimento, apesar do avanço científico.",
      {"A": "Canais de comunicação, transporte e lazer aparecem no §3, antes da referência à descrença.",
       "B": "Correta. O §5 trata da desigualdade crescente, apesar do avanço científico e tecnológico.",
       "C": "A redução da mortalidade e a longevidade estão no §3.",
       "D": "O domínio do fogo é citado no §2.",
       "E": "Agricultura e indústria modernas também aparecem no §2."},
      "Progressão temática"),

    q(4, "Interpretação: informação explícita",
      ctx(P5) + "De acordo com o texto, um problema crônico a ser enfrentado pela ciência e pela tecnologia nos países em desenvolvimento é a(o)",
      {"A": "desigualdade social", "B": "mecanização do trabalho", "C": "redução da mortalidade",
       "D": "movimento antivacina", "E": "financiamento da pesquisa"},
      "A",
      "O §5 afirma que a desigualdade é um problema mundial, mais agudo nos países em desenvolvimento, e que é nessa sociedade desigual que a ciência precisa se desenvolver e se legitimar.",
      {"A": "Correta. A desigualdade é o problema apontado como mais agudo nos países em desenvolvimento.",
       "B": "A substituição do trabalho humano aparece só como pergunta sobre o futuro (§6).",
       "C": "A redução da mortalidade é benefício da ciência, não problema.",
       "D": "O movimento antivacina ilustra a descrença na ciência no mundo todo (§4), não um problema crônico dos países em desenvolvimento.",
       "E": "O texto menciona a decisão sobre recursos, mas não aponta o financiamento como problema crônico."},
      "Compreensão: localização de informação"),

    q(5, "Coesão referencial: referente de pronomes",
      f"Texto-base: {REF}\n\nO referente do termo destacado em negrito (aqui em maiúsculas) está corretamente explicitado entre colchetes no seguinte trecho do",
      {"A": "parágrafo 2 - \"O empreendimento científico e tecnológico do ser humano ao longo de SUA história é, sem dúvida alguma, o principal responsável por tudo que a humanidade construiu até aqui.\" [empreendimento científico e tecnológico]",
       "B": "parágrafo 3 - \"ELAS são os fatores-chave para explicar a redução da mortalidade por várias doenças, como as doenças infecciosas, por exemplo, e o consequente aumento da longevidade dos seres humanos.\" [desafios e aspirações humanas]",
       "C": "parágrafo 4 - \"aborda a descrença do cidadão comum no conhecimento técnico e científico e, mais do que ISSO, um certo orgulho da própria ignorância sobre vários temas complexos\" [conhecimento técnico e científico]",
       "D": "parágrafo 5 - \"ESSE é um problema mundial, mas é mais agudo em países em desenvolvimento, como o Brasil\" [avanço científico e tecnológico]",
       "E": "parágrafo 5 - \"Também é ESSA sociedade que decidirá, por meio dos seus representantes, o quanto dos seus recursos deverá ser alocado para a empreitada científica e tecnológica.\" [sociedade desigual dos países em desenvolvimento]"},
      "E",
      "\"Essa sociedade\" retoma a \"sociedade desigual, repleta de problemas\" dos países em desenvolvimento, mencionada logo antes no §5. Nas demais, o referente indicado está errado.",
      {"A": "\"sua história\" é a história do ser humano, não do empreendimento.",
       "B": "\"Elas\" retoma \"a ciência e a tecnologia\", fatores-chave para a redução da mortalidade.",
       "C": "\"isso\" retoma \"a descrença do cidadão comum no conhecimento\", e não o próprio conhecimento.",
       "D": "\"Esse\" retoma o aumento da desigualdade, e não o avanço científico.",
       "E": "Correta. \"essa sociedade\" = a sociedade desigual dos países em desenvolvimento."},
      "Coesão referencial: pronomes pessoais, possessivos e demonstrativos"),

    q(6, "Classes de palavras: valores do \"que\"",
      f"Texto-base: {REF}\n\nNo trecho do parágrafo 4 \"Tim Nichols, um reconhecido pesquisador norte-americano, anunciou QUE seu livro The Death of Expertise, em português 'A Morte da Expertise', aborda a descrença do cidadão comum\", a palavra \"que\" exerce a mesma função da que está destacada em: {NEGRITO}",
      {"A": "\"a ciência nos permite analisar o mundo ao redor e ver além do QUE os olhos podem enxergar\" (parágrafo 2)",
       "B": "\"o principal responsável por tudo QUE a humanidade construiu até aqui\" (parágrafo 2)",
       "C": "\"Suas realizações estão presentes desde o domínio do fogo até as imensas potencialidades QUE derivam da moderna ciência da informação\" (parágrafo 2)",
       "D": "\"apesar de todas as evidências científicas em contrário, parecem corroborar QUE a análise de Nichols está correta\" (parágrafo 4)",
       "E": "\"problemas crônicos do subdesenvolvimento, QUE vão desde o acesso à saúde e à educação de qualidade até questões ambientais e urbanas\" (parágrafo 5)"},
      "D",
      "Em \"anunciou que seu livro [...] aborda\", o \"que\" é conjunção integrante: introduz a oração que completa o verbo (anunciou isto). O mesmo ocorre em \"corroborar que a análise de Nichols está correta\" (corroborar isto).",
      {"A": "\"do que\" = daquilo que: o \"que\" é pronome relativo, retomando o demonstrativo \"o\".",
       "B": "\"tudo que\": pronome relativo, retoma \"tudo\".",
       "C": "\"potencialidades que derivam\": pronome relativo, retoma \"potencialidades\".",
       "D": "Correta. Conjunção integrante: a oração é objeto de \"corroborar\".",
       "E": "\"problemas [...], que vão\": pronome relativo, em oração adjetiva explicativa."},
      "Morfossintaxe do \"que\": conjunção integrante e pronome relativo"),

    q(7, "Adjetivo com valor opinativo",
      f"Texto-base: {REF}\n\nO trecho do texto em que a presença do adjetivo destacado em negrito (aqui em maiúsculas) tem a função de expressar a opinião do autor é",
      {"A": "\"A produção CIENTÍFICA movida simplesmente por essa curiosidade tem sido capaz de abrir novas fronteiras do conhecimento\" (parágrafo 1)",
       "B": "\"passando pela domesticação dos animais, pelo surgimento da agricultura e da indústria MODERNAS\" (parágrafo 2)",
       "C": "\"Viver mais tempo e com mais saúde, trabalhar menos e ter mais tempo DISPONÍVEL para o lazer\" (parágrafo 3)",
       "D": "\"o movimento antivacinas ou mesmo a desconfiança sobre a fatalidade do aquecimento GLOBAL\" (parágrafo 4)",
       "E": "\"a relação entre ciência, tecnologia e sociedade é muito mais complexa do que a pergunta SIMPLÓRIA sobre qual seria a utilidade prática da produção científica.\" (parágrafo 6)"},
      "E",
      "\"Simplória\" é adjetivo avaliativo: julga a pergunta como ingênua, revelando a opinião do autor. Os demais adjetivos são classificatórios ou descritivos.",
      {"A": "\"científica\" classifica o tipo de produção; não expressa juízo.",
       "B": "\"modernas\" situa no tempo a agricultura e a indústria; é descritivo.",
       "C": "\"disponível\" descreve o tempo livre, sem avaliação.",
       "D": "\"global\" classifica a abrangência do aquecimento.",
       "E": "Correta. \"simplória\" carrega juízo de valor do autor sobre a pergunta."},
      "Semântica: adjetivos classificatórios e avaliativos (modalização)"),

    q(8, "Concordância verbal com a partícula \"se\"",
      f"A concordância do verbo destacado em negrito (aqui em maiúsculas) atende às exigências da norma-padrão da língua portuguesa em:",
      {"A": "Ao considerar as melhorias na qualidade de vida da população, CONSTATA-se a importância do papel das pesquisas em ciência e tecnologia.",
       "B": "Nos últimos anos, CRIOU-se inúmeros programas computacionais capazes de reproduzir o comportamento humano na realização de tarefas, como assistentes de voz, mecanismos de pesquisa e carros autônomos.",
       "C": "Para atender às demandas da humanidade, AMPLIOU-se as pesquisas relativas às doenças que resultam em maiores índices de mortalidade.",
       "D": "Para facilitar a interação entre turistas em viagens internacionais, PRECISAM-se de novas tecnologias de tradução automática.",
       "E": "Quando se ANALISA os índices de mortalidade por dengue no Brasil, fica evidente que é necessário investir em esclarecimento da população por meio de campanhas educativas."},
      "A",
      "Com verbo transitivo direto, o \"se\" é pronome apassivador e o verbo concorda com o sujeito paciente: \"constata-se a importância\" (singular). Com verbo transitivo indireto, o \"se\" indetermina o sujeito e o verbo fica no singular.",
      {"A": "Correta. Sujeito paciente singular (\"a importância\"): constata-se.",
       "B": "Sujeito paciente plural (\"inúmeros programas\"): criaram-se.",
       "C": "Sujeito paciente plural (\"as pesquisas\"): ampliaram-se.",
       "D": "\"Precisar de\" é transitivo indireto: o \"se\" indetermina o sujeito e o verbo fica no singular, precisa-se de.",
       "E": "Sujeito paciente plural (\"os índices\"): analisam-se."},
      "Concordância verbal: voz passiva sintética e índice de indeterminação do sujeito"),

    q(9, "Ortografia: emprego do hífen (Acordo de 1990)",
      "No trecho do parágrafo 4 \"Vários fenômenos sociais recentes, como o movimento ANTIVACINAS\", a palavra destacada em negrito (aqui em maiúsculas) é formada pelo prefixo \"anti\" e o substantivo \"vacina\", sem emprego do hífen, segundo o Novo Acordo Ortográfico.\n\nDe acordo com as regras de emprego do hífen, esse sinal gráfico foi utilizado corretamente, em todas as palavras, de acordo com a norma-padrão da língua portuguesa, em:",
      {"A": "anti-concepcional, contra-ataque, pré-escolar", "B": "anti-inflamatório, auto-hipnose, micro-ondas",
       "C": "anti-social, semi-aberto, sem-terra", "D": "extra-oficial, auto-conhecimento, anti-caspa",
       "E": "pré-história, inter-racial, anti-depressivo"},
      "B",
      "Usa-se hífen quando o prefixo termina na mesma vogal que inicia o segundo elemento (anti-inflamatório, micro-ondas) e diante de h (auto-hipnose).",
      {"A": "Anticoncepcional se escreve junto; contra-ataque e pré-escolar estão corretos.",
       "B": "Correta. Vogais iguais (anti-inflamatório, micro-ondas) e segundo elemento com h (auto-hipnose).",
       "C": "Antissocial e semiaberto: sem hífen, com o s dobrado no primeiro caso; sem-terra está correto.",
       "D": "Extraoficial, autoconhecimento e anticaspa se escrevem sem hífen.",
       "E": "Antidepressivo se escreve junto; pré-história e inter-racial estão corretos."},
      "Acordo Ortográfico de 1990: Base XVI (hífen com prefixos)"),

    q(10, "Conectivos: valor de \"portanto\"",
      ctx(P5) + "No trecho do parágrafo 5 \"É, PORTANTO, nessa sociedade desigual, repleta de problemas, que a atividade científica e tecnológica precisa se desenvolver e se legitimar.\", a palavra destacada em negrito (aqui em maiúsculas) pode ser substituída, sem prejuízo do sentido, por",
      {"A": "à medida que", "B": "no entanto", "C": "por conseguinte", "D": "porquanto", "E": "uma vez que"},
      "C",
      "\"Portanto\" introduz conclusão; \"por conseguinte\" tem o mesmo valor conclusivo.",
      {"A": "\"à medida que\" expressa proporção.",
       "B": "\"no entanto\" expressa oposição (adversativa).",
       "C": "Correta. Conclusão: portanto = por conseguinte.",
       "D": "\"porquanto\" expressa causa ou explicação.",
       "E": "\"uma vez que\" expressa causa."},
      "Conjunções coordenativas conclusivas"),

    q(11, "Semântica: relação de oposição entre verbos",
      f"Texto-base: {REF}\nTrecho do §6: \"Quais são as condições sociais que limitam ou impulsionam a atividade científica?\"\n\n"
      "No desenvolvimento do texto, estabelece-se uma relação de oposição de sentido entre os verbos",
      {"A": "\"anunciar\" e \"abordar\" (parágrafo 4)", "B": "\"aumentar\" e \"abundar\" (parágrafo 5)",
       "C": "\"corroborar\" e \"enfrentar\" (parágrafo 4)", "D": "\"limitar\" e \"impulsionar\" (parágrafo 6)",
       "E": "\"reduzir\" e \"separar\" (parágrafo 3)"},
      "D",
      "\"Limitar\" (restringir) e \"impulsionar\" (estimular) têm sentidos opostos e aparecem lado a lado, ligados por \"ou\", no §6.",
      {"A": "Anunciar e abordar não se opõem: o autor anunciou que o livro aborda o tema.",
       "B": "Aumentar e abundar têm sentidos próximos, não opostos.",
       "C": "Corroborar (confirmar) e enfrentar não formam par de opostos.",
       "D": "Correta. Limitar e impulsionar são antônimos no contexto.",
       "E": "Reduzir as distâncias que nos separam: os verbos não se opõem."},
      "Semântica: antonímia em contexto"),

    q(12, "Pontuação: emprego da vírgula",
      "A vírgula está empregada de acordo com as exigências da norma-padrão da língua portuguesa em:",
      {"A": "A formação de cientistas brasileiros que respeitem as características culturais e étnicas das diferentes regiões do país, deve ser prioridade das universidades públicas.",
       "B": "Com o objetivo de ajudar a entender os desafios atuais da sociedade brasileira, o governo deveria financiar pesquisas na área das ciências humanas e sociais.",
       "C": "É necessário criar grandes bancos de dados, que sejam municiados pelos estudos científicos para que os biomas brasileiros sejam preservados e contribuam para o crescimento sustentável.",
       "D": "É preciso criar em todas as áreas do conhecimento, projetos governamentais que possam produzir soluções para os grandes desafios atuais e futuros da sociedade brasileira.",
       "E": "O Brasil e os países em desenvolvimento, precisam implementar uma agenda que contribua para a preservação e a restauração da fauna e da flora dos ecossistemas nacionais."},
      "B",
      "A vírgula em B separa o adjunto adverbial de finalidade deslocado para o início da frase, uso correto. Nas demais, a vírgula separa sujeito e verbo, verbo e complemento, ou transforma uma oração restritiva em explicativa.",
      {"A": "A vírgula separa o sujeito (\"A formação [...] do país\") do verbo \"deve ser\".",
       "B": "Correta. Vírgula após adjunto adverbial anteposto (\"Com o objetivo de...\").",
       "C": "A oração \"que sejam municiados...\" restringe quais bancos de dados se quer criar; a vírgula a torna explicativa e altera o sentido.",
       "D": "O adjunto \"em todas as áreas do conhecimento\" está intercalado com uma só vírgula, que acaba separando o verbo \"criar\" de seu objeto \"projetos governamentais\".",
       "E": "A vírgula separa o sujeito composto do verbo \"precisam\"."},
      "Pontuação: vírgula com adjuntos adverbiais, entre termos essenciais e em orações adjetivas"),

    q(13, "Concordância nominal com sujeito composto",
      "De acordo com as regras de concordância nominal da norma-padrão da língua portuguesa, a palavra destacada em negrito (aqui em maiúsculas) está empregada corretamente em:",
      {"A": "As pesquisas para a cura de doenças e a busca de solução para os problemas ambientais estão VINCULADAS ao aumento das verbas do financiamento governamental.",
       "B": "A ampliação dos institutos de pesquisa e o fomento às universidades públicas são SOLICITADAS constantemente pela comunidade científica nacional.",
       "C": "Nos países em desenvolvimento, o investimento governamental em alunos do ensino superior e a promoção de grupos de pesquisa são ESCASSAS se comparadas aos países desenvolvidos.",
       "D": "Os testes para avaliar a efetividade das vacinas e as publicações científicas sobre os efeitos da covid-19 foram FINANCIADAS por empresas farmacêuticas internacionais.",
       "E": "O vasto território brasileiro e a nossa incrível diversidade de biomas são DECISIVAS para a produção de recursos naturais, o sequestro de carbono e a preservação da biodiversidade."},
      "A",
      "O predicativo concorda com o sujeito composto: se os núcleos são todos femininos, vai ao feminino plural; se há núcleo masculino, prevalece o masculino plural.",
      {"A": "Correta. \"As pesquisas\" e \"a busca\" são femininos: vinculadas.",
       "B": "\"A ampliação\" e \"o fomento\": com núcleo masculino, solicitados.",
       "C": "\"o investimento\" e \"a promoção\": escassos.",
       "D": "\"Os testes\" e \"as publicações\": financiados.",
       "E": "\"O vasto território\" e \"a nossa diversidade\": decisivos."},
      "Concordância nominal: predicativo com sujeito composto de gêneros diferentes"),

    q(14, "Formação de palavras: prefixos de negação",
      "O grupo em que todas as palavras apresentam prefixo que expressa negação é",
      {"A": "desconfiança, inferioridade, invasão", "B": "descrença, inconveniência, impaciência",
       "C": "desenvolvimento, descrição, infelicidade", "D": "desigualdade, indústria, infecção",
       "E": "despeito, descendência, imoralidade"},
      "B",
      "Em B, todos os prefixos negam a base: des- + crença, in- + conveniência, im- + paciência.",
      {"A": "Inferioridade (de inferior) não tem prefixo de negação, e invasão tem in- com sentido de movimento para dentro.",
       "B": "Correta. des-crença, in-conveniência, im-paciência: todos negam a base.",
       "C": "Desenvolvimento e descrição não têm prefixo de negação (o \"des\" não nega uma base).",
       "D": "Indústria e infecção não têm prefixo negativo.",
       "E": "Despeito e descendência não têm prefixo de negação."},
      "Morfologia: derivação prefixal e prefixos de negação"),

    q(15, "Emprego do pronome relativo \"onde\"",
      ctx(P5) + "No trecho do parágrafo 5 \"Esse é um problema mundial, mas é mais agudo em países em desenvolvimento, como o Brasil, ONDE ainda abundam problemas crônicos do subdesenvolvimento\", a palavra \"onde\" está empregada de acordo com as exigências da norma-padrão da língua portuguesa.\n\nO mesmo acontece em: " + NEGRITO,
      {"A": "A inteligência artificial tem possibilitado a democratização de vários serviços, ONDE é necessário destacar o acesso igualitário à informação.",
       "B": "Os biomas brasileiros ONDE tem ocorrido o maior número de ameaças ambientais nos últimos anos são a Amazônia e o Pantanal.",
       "C": "Os cientistas devem ter maior preocupação com determinados grupos populacionais ONDE as pesquisas sobre habitação, água e saneamento sejam mais necessárias.",
       "D": "Os pesquisadores precisam desenvolver estudos aprofundados ONDE as principais doenças do país possam ser combatidas.",
       "E": "Vivemos em uma época ONDE as pessoas que negam a ciência se recusam a vacinar seus filhos."},
      "B",
      "Na norma-padrão, \"onde\" retoma lugar físico. Em B, retoma \"os biomas brasileiros\", que são lugares.",
      {"A": "\"serviços\" não é lugar; caberia \"entre os quais\".",
       "B": "Correta. \"biomas\" são lugares: onde = nos quais.",
       "C": "\"grupos populacionais\" não são lugar; caberia \"para os quais\" ou \"nos quais\".",
       "D": "\"estudos\" não são lugar; caberia \"pelos quais\" ou \"com os quais\".",
       "E": "\"época\" indica tempo; o adequado é \"em que\"."},
      "Pronome relativo \"onde\": emprego restrito a lugar"),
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
    unicos = json.load(open(os.path.join(BASE, "dados", "cesgranrio_provas", "cnu2024_cadernos_unicos.json"), encoding="utf-8"))
    g = [c for c in unicos if c["turno"] == "manha" and "BLOCO 8" in c["titulo"] and "GABARITO 1" in c["titulo"]]
    assert len(g) == 1, g
    oficial = {int(k): v for k, v in g[0]["respostas"].items()}
    for item in QUESTOES:
        n = int(item["id"].rsplit("_", 1)[1])
        assert oficial[n] == item["correct"], f"{item['id']}: {item['correct']} x oficial {oficial[n]}"


def main():
    with open(ARQ, encoding="utf-8") as f:
        banco = json.load(f)
    backup = os.path.join(BASE, f"questions.backup_{date.today():%Y%m%d}_antes_lote_b2b.json")
    if not os.path.exists(backup):
        shutil.copyfile(ARQ, backup)
    for item in QUESTOES:
        validar(item)
    conferir_gabarito_oficial()
    restantes = [x for x in banco if not str(x.get("id", "")).startswith(PREFIXO)]
    banco_novo = restantes + QUESTOES
    with open(ARQ, "w", encoding="utf-8") as f:
        json.dump(banco_novo, f, ensure_ascii=False, indent=2)
    print(f"Lote B2b (Português CNU bloco 8): {len(QUESTOES)} questões (banco: {len(restantes)} -> {len(banco_novo)})")
    print(f"Backup: {os.path.basename(backup)}")


if __name__ == "__main__":
    main()
