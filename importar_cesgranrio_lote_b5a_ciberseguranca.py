"""Fase B, lote B5a: Segurança da Informação e Cibersegurança (Cesgranrio, BNDES 2024, Prova 2).

Fonte: BNDES, Seleção Pública Edital nº 01/2024 (Fundação Cesgranrio), prova objetiva da manhã de
13/10/2024, Analista / Análise de Sistemas - Cibersegurança (Prova 2), questões 37 a 40, 42, 44 a 49,
51 a 55, 57, 58 e 60 a 70. Já estavam no banco (lote piloto): 36, 41, 43, 50, 56 e 59. Caderno e
"Gabarito Final, após avaliação dos recursos" baixados da página oficial do BNDES em 01/12/2026.

Uso: python importar_cesgranrio_lote_b5a_ciberseguranca.py   (idempotente)
"""
import json
import os
import shutil
import sys
from datetime import date

BASE = os.path.dirname(os.path.abspath(__file__))
ARQ = os.path.join(BASE, "questions.json")
PREFIXO = "cesg_b5a_bndes2024_ciber_"
URL_PAGINA = "https://www.bndes.gov.br/wps/portal/site/home/quem-somos/trabalhar-no-bndes/concursos-selecao-publica-2024"
SEG = dict(subject="Segurança da Informação", category="ti", cargos=["auditor_ti"], escopo="edital_ba_2022")


def q(numero, topic, question, options, correct, explanation, option_explanations, fundamento):
    return {
        "id": f"{PREFIXO}{numero}", "topic": topic,
        "source": f"Cesgranrio - BNDES (2024) - Analista / Análise de Sistemas - Cibersegurança (Prova 2), questão {numero}",
        "question": question, "options": options, "correct": correct, "explanation": explanation,
        "option_explanations": option_explanations, "fundamento": fundamento,
        "banca": "CESGRANRIO", "certame": "BNDES 2024", "nivel": "superior",
        "gabarito_oficial_conferido": True, "gabarito_status": "definitivo", "origem": URL_PAGINA, "lote": "B5a",
        **SEG,
    }


QUESTOES = [
    q(37, "Etapas de um ataque: varredura (scan)",
      "O tipo de incidente de segurança mais reportado anualmente ao CERT.br é conhecido como SCAN e engloba as notificações de varreduras em redes de computadores (scans).\n\nO fato de este ser o tipo de incidente mais reportado não é incomum, pois a varredura é usualmente a",
      {"A": "segunda etapa de um ataque que interage com os sistemas-alvo, utilizando-se de ferramentas para testar diversas senhas.",
       "B": "única etapa de um ataque sem interação com os sistemas-alvo, sendo utilizada em praticamente todos os tipos de ataque.",
       "C": "última etapa de um ataque, buscando percorrer os sistemas afetados e garantir que eles não contenham registros do ataque.",
       "D": "primeira etapa de um ataque, utilizando-se de técnicas de engenharia social.",
       "E": "primeira etapa em que ocorre interação com os sistemas-alvo, sendo utilizada em praticamente todos os tipos de ataque."},
      "E",
      "A varredura é, em geral, o primeiro contato ativo do atacante com os sistemas-alvo, para identificar hosts, portas e serviços. Como antecede quase todo tipo de ataque, é o incidente mais notificado.",
      {"A": "Testar senhas é ataque de força bruta, posterior ao reconhecimento; a varredura não é a segunda etapa.",
       "B": "A varredura interage com os sistemas-alvo (envia pacotes); não é etapa sem interação.",
       "C": "Apagar rastros é etapa final; a varredura vem no início.",
       "D": "Varredura é técnica de rede, não de engenharia social.",
       "E": "Correta. É a primeira etapa com interação com o alvo, presente em quase todos os ataques."},
      "Cartilha de Segurança e estatísticas do CERT.br; fases de um ataque (reconhecimento ativo)"),

    q(38, "Criptografia: confidencialidade, integridade e autenticidade",
      "Durante muitos séculos, a criptografia era utilizada apenas para proteger a confidencialidade das mensagens. Entretanto, ao final do século XX uma nova forma de criptografia foi criada. Esta, em conjunto com outras técnicas, permite proteger a integridade, a confidencialidade e a autenticidade das informações que são transmitidas. Considere a transmissão de uma mensagem (M) de R para J.\n\nUma solução de segurança que protege a integridade, a confidencialidade e a autenticidade das informações, durante essa transmissão, é a solução realizada com os seguintes procedimentos de R:",
      {"A": "cifrar M com chave simétrica k, gerando a cifra C; transmitir k e C para J; e depois transmitir M em claro para ser conferido por J.",
       "B": "cifrar M com a chave secreta (Sr) de R, gerando a cifra C1; cifrar C1 com a chave secreta de J (Sj), gerando a cifra C2; e transmitir C2 para J.",
       "C": "cifrar M com a chave pública de R (Pr), gerando a cifra C1; cifrar C1 com a chave secreta de R (Sr), gerando a cifra C2; transmitir C2 e M em claro para ser conferido por J.",
       "D": "cifrar M com a chave secreta de R (Sr), gerando a cifra C1; cifrar C1 com a chave pública de J (Pj), gerando a cifra C2; transmitir C2 e um hash H(M) para ser conferido por J.",
       "E": "cifrar M com a chave simétrica k, gerando a cifra C; transmitir C e um hash H(M) para ser conferido por J."},
      "D",
      "Cifrar com a chave privada de R prova a autoria (autenticidade); cifrar o resultado com a chave pública de J garante que só J leia (confidencialidade); o hash H(M) permite a J conferir que a mensagem não foi alterada (integridade).",
      {"A": "Enviar a chave k junto com C e depois M em claro destrói a confidencialidade e não prova a autoria.",
       "B": "R não tem a chave secreta de J; cifrar com ela é impossível e inverteria o modelo de chaves.",
       "C": "Cifrar com a própria chave pública e enviar M em claro elimina a confidencialidade.",
       "D": "Correta. Chave privada de R (autenticidade), chave pública de J (confidencialidade) e hash (integridade).",
       "E": "Sem assinatura com chave privada não há autenticidade, e a distribuição de k fica sem solução."},
      "Criptografia assimétrica: assinatura com chave privada, sigilo com chave pública do destinatário, hash para integridade"),

    q(39, "Bases de vulnerabilidades: NVD",
      "Um dos principais desafios dos sistemas informatizados permanentemente conectados é se manter seguro frente às novas ameaças que surgem continuamente. Um recurso importante nesse contexto é o National Vulnerabilities Database (NVD).\n\nA NVD é uma base de dados que pode ser usada para",
      {"A": "conhecer os novos ataques zero-day que serão ainda empregados.", "B": "criar uma tabela de tipos de malware conhecidos.",
       "C": "elencar uma lista das principais atualizações a serem aplicadas para se proteger de vulnerabilidades desconhecidas.",
       "D": "gerar um relatório de estruturas vulneráveis a ataques físicos.",
       "E": "listar um conjunto de vulnerabilidades já descobertas para serem consertadas."},
      "E",
      "A NVD, mantida pelo NIST, cataloga vulnerabilidades já conhecidas (identificadas por CVE), com pontuação de gravidade e referências, apoiando a priorização de correções.",
      {"A": "Zero-day é vulnerabilidade ainda não divulgada; por definição, não está na base.",
       "B": "A NVD cataloga vulnerabilidades, não tipos de malware.",
       "C": "Não há atualização contra vulnerabilidade desconhecida; a base trata das já descobertas.",
       "D": "O foco é vulnerabilidade de software e hardware, não estruturas físicas.",
       "E": "Correta. Lista vulnerabilidades conhecidas para que sejam corrigidas."},
      "NIST National Vulnerability Database (CVE, CVSS)"),

    q(40, "NIST Cybersecurity Framework: níveis de implementação (tiers)",
      "O NIST cybersecurity framework (NCF) é um documento que provê organizações com instruções para melhorar o gerenciamento de riscos de segurança cibernética. Uma das sugestões é a representação da maturidade do gerenciamento e da governança de ameaças cibernéticas através de níveis (tiers). Considere que duas organizações, W e Y, utilizam-se do NCF como referência e indicam que estão, respectivamente, nos tiers 3 e 4. As organizações W e Y estão em níveis diferentes de maturidade e, por isso, têm características específicas em alguns aspectos.\n\nQuais são essas características específicas?",
      {"A": "Y implementa o gerenciamento de risco cibernético de maneira irregular e por iniciativas pontuais de colaboradores.",
       "B": "W gerencia os riscos cibernéticos em um nível organizacional, mas ainda sem a percepção de que esse gerenciamento é parte da cultura organizacional, como ocorre na organização Y.",
       "C": "W está mais protegida contra ataques cibernéticos do que a organização Y.",
       "D": "W e Y, embora estejam em níveis distintos, cuidam da segurança sem estabelecimento formal das práticas e procedimentos.",
       "E": "Y se encontra no nível mais alto de maturidade, não sendo mais necessário se atualizar a novos riscos cibernéticos."},
      "B",
      "Tier 3 (Repetível): práticas formalmente aprovadas e gestão de risco em toda a organização. Tier 4 (Adaptativo): gestão de risco cibernético incorporada à cultura organizacional e ajustada continuamente a novas ameaças.",
      {"A": "Gestão irregular e pontual descreve o Tier 1 (Parcial), não o Tier 4.",
       "B": "Correta. W (Tier 3) gere riscos em nível organizacional; Y (Tier 4) já os incorporou à cultura.",
       "C": "Tier mais baixo não significa mais proteção; W está em nível inferior a Y.",
       "D": "A partir do Tier 3, as práticas são formalmente estabelecidas.",
       "E": "O Tier 4 é adaptativo justamente porque se atualiza continuamente diante de novas ameaças."},
      "NIST Cybersecurity Framework: Implementation Tiers (Parcial, Informado pelo Risco, Repetível, Adaptativo)"),

    q(42, "ISO/IEC 29100: princípio de acesso e participação individual",
      "A ABNT NBR ISO/IEC 29100:2020 estabelece uma estrutura de alto nível para a proteção de dados pessoais (DP) dentro de sistemas de tecnologia da informação e de comunicação (TIC). Essa norma recomenda que a alta direção da organização, envolvida no tratamento de DP, estabeleça uma política de privacidade com base em princípios de privacidade que orientem a sua concepção, o seu desenvolvimento e a sua implementação. Dentre os princípios de privacidade adotados nessa norma, há um que permite que os responsáveis pelos DP questionem a exatidão e a integridade dos DP e que tais DP sejam aperfeiçoados, corrigidos ou removidos, conforme apropriado e possível no contexto específico.\n\nEsse princípio de privacidade é o de",
      {"A": "abertura, transparência e notificação", "B": "acesso e participação individual", "C": "compliance com a privacidade",
       "D": "precisão e qualidade", "E": "responsabilização"},
      "B",
      "O princípio de acesso e participação individual dá ao titular dos dados a possibilidade de acessar, questionar a exatidão e obter correção ou remoção de seus dados pessoais.",
      {"A": "Abertura e transparência tratam de informar políticas e práticas de tratamento.",
       "B": "Correta. Acesso e participação individual: o titular questiona e obtém correção ou remoção.",
       "C": "Compliance trata de verificar e demonstrar a conformidade da organização.",
       "D": "Precisão e qualidade é dever do controlador de manter os dados exatos; o direito do titular de contestar está em acesso e participação.",
       "E": "Responsabilização trata da prestação de contas do controlador."},
      "ABNT NBR ISO/IEC 29100:2020, princípios de privacidade"),

    q(44, "Continuidade de negócios (ISO 22313): BIA e avaliação de riscos",
      "Um Sistema de Gestão de Continuidade de Negócios (SGCN) aumenta o nível de resposta e prontidão da organização para continuar operando durante disrupções. A ABNT NBR ISO 22313:2020 define os seis elementos da gestão de continuidade de negócios.\n\nO elemento que fornece o resultado que permite à organização determinar parâmetros apropriados para as suas estratégias e soluções de continuidade de negócios é o de",
      {"A": "análise de impacto nos negócios e avaliação de riscos",
       "B": "avaliação da documentação e das capacidades de continuidade de negócios",
       "C": "planejamento e controle operacional", "D": "planos e procedimentos de continuidade de negócios", "E": "programa de exercícios"},
      "A",
      "A análise de impacto nos negócios (BIA) e a avaliação de riscos definem prioridades, prazos de recuperação e requisitos de recursos, que são os parâmetros para escolher estratégias e soluções de continuidade.",
      {"A": "Correta. BIA e avaliação de riscos fornecem os parâmetros para as estratégias.",
       "B": "A avaliação da documentação e das capacidades verifica o que já foi implantado; vem depois.",
       "C": "Planejamento e controle operacional organiza a execução do programa.",
       "D": "Planos e procedimentos documentam a resposta, a partir das estratégias já escolhidas.",
       "E": "Exercícios testam as soluções implantadas."},
      "ABNT NBR ISO 22313:2020 e ISO 22301:2020, cláusula 8 (BIA, avaliação de riscos e estratégias)"),

    q(45, "Gestão de incidentes (ISO/IEC 27035-1): fase de resposta",
      "A ABNT NBR ISO/IEC 27035-1:2023 destina-se a complementar outras normas e documentos que fornecem orientação sobre a investigação e preparação para investigar incidentes de segurança da informação. Conforme definido nessa norma, o processo de gestão de incidentes de segurança da informação consiste em cinco fases distintas. Há uma fase na qual pode ocorrer a necessidade de invocar medidas do plano de continuidade de negócios ou do plano de recuperação de desastre para os incidentes que excedam determinados limites organizacionais para as equipes de resposta a incidentes.\n\nEssa fase é a de",
      {"A": "avaliar e decidir", "B": "detectar e comunicar", "C": "lições aprendidas", "D": "planejar e preparar", "E": "responder"},
      "E",
      "As cinco fases são planejar e preparar, detectar e comunicar, avaliar e decidir, responder e lições aprendidas. É na resposta que, se o incidente ultrapassa a capacidade das equipes, se acionam o plano de continuidade ou o de recuperação de desastres.",
      {"A": "Avaliar e decidir classifica o evento como incidente e decide o tratamento; a execução vem depois.",
       "B": "Detectar e comunicar identifica e notifica o evento.",
       "C": "Lições aprendidas ocorre depois do incidente, para melhorar o processo.",
       "D": "Planejar e preparar é anterior a qualquer incidente.",
       "E": "Correta. Na resposta pode ser preciso acionar a continuidade de negócios ou a recuperação de desastres."},
      "ABNT NBR ISO/IEC 27035-1:2023, fases do processo de gestão de incidentes"),

    q(46, "ISO 22301: benefícios de um SGCN por perspectiva",
      "De acordo com a ABNT NBR ISO 22301:2020, um Sistema de Gestão de Continuidade de Negócios (SGCN) reforça a importância de entender as necessidades da organização e a imprescindibilidade de estabelecimento de uma política e de objetivos para a continuidade dos negócios.\n\nConforme essa norma, um dos benefícios para a organização, da perspectiva de processos internos, é que um SGCN",
      {"A": "cria vantagem competitiva.", "B": "melhora a capacidade de permanecer eficaz durante as disrupções.",
       "C": "protege e melhora a sua reputação e credibilidade.", "D": "reduz a exposição legal e financeira.",
       "E": "reduz custos diretos e indiretos de disrupções."},
      "B",
      "A norma agrupa os benefícios do SGCN por perspectiva: de negócio, financeira, das partes interessadas e de processos internos. Na de processos internos está melhorar a capacidade de permanecer eficaz durante as disrupções.",
      {"A": "Vantagem competitiva é benefício da perspectiva de negócio.",
       "B": "Correta. Permanecer eficaz durante disrupções é benefício de processos internos.",
       "C": "Reputação e credibilidade são benefícios da perspectiva das partes interessadas.",
       "D": "Redução da exposição legal e financeira é da perspectiva financeira.",
       "E": "Redução de custos de disrupções também é da perspectiva financeira."},
      "ABNT NBR ISO 22301:2020, Introdução (benefícios do SGCN)"),

    q(47, "Ataques ativos: disfarce (masquerade)",
      "O ataque é um ato intencional no qual um adversário procura evadir serviços de segurança e violar a política de segurança de um sistema. Os ataques passivos são muito difíceis de detectar, pois não envolvem alteração dos dados trafegados na rede. Por outro lado, os ataques ativos envolvem alguma modificação do fluxo de dados ou a criação de um fluxo falso.\n\nDentre os exemplos de ataques, há o ataque de disfarce, cujo objetivo é o de",
      {"A": "coletar informações, com base na escuta do fluxo de dados transmitido na linha de comunicação.",
       "B": "ganhar conhecimento por inferência, com base nas características observáveis do fluxo de dados.",
       "C": "provocar a sobrecarga da rede como um tipo de obstrução, com a finalidade de causar uma interrupção.",
       "D": "consumir e esgotar os recursos do sistema da vítima, como ciclos de CPU, memória e espaço em disco.",
       "E": "ganhar acesso a um sistema ou desempenhar uma ação maliciosa, por posar ilegitimamente como uma entidade autorizada."},
      "E",
      "No disfarce (masquerade), o atacante se faz passar por uma entidade autorizada para obter acesso ou praticar ação maliciosa. É ataque ativo.",
      {"A": "Escuta do fluxo é ataque passivo de interceptação (eavesdropping).",
       "B": "Inferência pelas características do tráfego é análise de tráfego, também passiva.",
       "C": "Sobrecarga da rede é negação de serviço.",
       "D": "Esgotar recursos da vítima também é negação de serviço.",
       "E": "Correta. Disfarce é posar ilegitimamente como entidade autorizada."},
      "Classificação de ataques (RFC 4949 e X.800): passivos e ativos; disfarce, repetição, modificação e negação de serviço"),

    q(48, "Varredura furtiva de portas: idle scan",
      "A varredura de porta de comunicação visa fazer uma avaliação em massa do alvo e a identificação de serviços buscando os corredores de entrada mais poderosos. A técnica de varredura de porta TCP explora o 3-way handshake do TCP para determinar se uma porta de comunicação da vítima está aberta ou fechada. Dentre os exemplos de uso dessa técnica, há um que protege o endereço IP do atacante, pois faz uso de um zumbi para fazer a varredura de porta TCP da vítima.\n\nEssa técnica de varredura furtiva de porta TCP é conhecida como varredura TCP",
      {"A": "FIN", "B": "ACK", "C": "IDLE", "D": "NULL", "E": "XMAS"},
      "C",
      "Na idle scan, o atacante usa um host zumbi ocioso e observa a variação do campo IP ID dele para deduzir o estado das portas da vítima, sem enviar pacotes com o próprio endereço.",
      {"A": "A FIN scan envia segmentos com FIN a partir do próprio atacante.",
       "B": "A ACK scan mapeia regras de firewall, também a partir do atacante.",
       "C": "Correta. Idle scan usa um zumbi e esconde o IP do atacante.",
       "D": "A NULL scan envia segmentos sem flags, a partir do atacante.",
       "E": "A XMAS scan liga FIN, PSH e URG, também a partir do atacante."},
      "Técnicas de varredura TCP (Nmap): idle scan com host zumbi"),

    q(49, "Ataques a protocolos de rede: servidor DHCP falso",
      "Muitos protocolos de rede possuem vulnerabilidades que, quando exploradas com sucesso por um adversário, causam problemas graves na operação da infraestrutura da rede ou de serviços de rede. Dentre os possíveis ataques aos protocolos de comunicação usados nas redes IP, há um ataque no qual a entidade hostil recebe a mensagem do dispositivo solicitante e consegue responder a essa mensagem antes do servidor DHCP legítimo. Dessa forma, o dispositivo solicitante confirmará o recebimento dos parâmetros de configuração de rede fornecidos pela entidade hostil.\n\nEssa entidade hostil é conhecida como DHCP",
      {"A": "Rogue Server", "B": "Bypass Server", "C": "Snooping Server", "D": "Inspection Server", "E": "Monitoring Server"},
      "A",
      "O servidor DHCP falso (rogue) responde antes do legítimo e entrega parâmetros maliciosos (gateway ou DNS do atacante). A defesa típica é o DHCP snooping no switch.",
      {"A": "Correta. Rogue DHCP server: servidor não autorizado que responde aos clientes.",
       "B": "\"Bypass server\" não designa esse ataque.",
       "C": "DHCP snooping é a defesa do switch contra servidores falsos, não o atacante.",
       "D": "Inspeção (como a Dynamic ARP Inspection) é mecanismo de defesa.",
       "E": "\"Monitoring server\" não designa o ataque."},
      "Ataques à camada de enlace e ao DHCP: rogue server e DHCP snooping"),

    q(51, "Códigos maliciosos: formjacking",
      "O código malicioso é aquele programa de computador que tem o potencial de danificar sua vítima, mas nem sempre age dessa forma. Alguns códigos maliciosos optam por furtar dados pessoais, enquanto outros usam recursos de computação da vítima em benefício próprio, sem o conhecimento ou a autorização da vítima. Dentre esses códigos maliciosos, existe uma certa categoria que visa utilizar código Javascript malicioso para furtar dados de cartão de crédito e outras informações preenchidas em páginas de pagamento de web sites de e-Commerce.\n\nEssa categoria de códigos maliciosos é conhecida como",
      {"A": "worm", "B": "formjacking", "C": "downloader", "D": "ransomware", "E": "cryptojacking"},
      "B",
      "Formjacking é a injeção de JavaScript malicioso em páginas de pagamento para capturar os dados digitados nos formulários, como os do cartão de crédito.",
      {"A": "Worm se propaga sozinho pela rede.",
       "B": "Correta. Formjacking captura dados de formulários de pagamento por JavaScript malicioso.",
       "C": "Downloader baixa e instala outros códigos maliciosos.",
       "D": "Ransomware sequestra dados por criptografia e exige resgate.",
       "E": "Cryptojacking usa recursos da vítima para minerar criptomoeda."},
      "Tipos de código malicioso"),

    q(52, "Engenharia social: tailgating",
      "A engenharia social é uma técnica de manipulação que visa persuadir pessoas a cometerem erros ou burlar políticas de segurança, de forma que o adversário tenha êxito em ações maliciosas que não seriam viáveis sem a participação da vítima. Dentre os métodos mais comuns de engenharia social, existe um que tem como objetivo seguir um membro autorizado da equipe em uma área de acesso restrito e se aproveitar da cortesia social para fazer com que a pessoa segure a porta para o atacante ou para convencer a pessoa de que o atacante também está autorizado a ficar na área de acesso restrito.\n\nEsse método de engenharia social é conhecido como",
      {"A": "baiting", "B": "phishing", "C": "smishing", "D": "tailgating", "E": "honeytrap"},
      "D",
      "Tailgating (ou piggybacking) é entrar em área restrita logo atrás de pessoa autorizada, explorando a cortesia social.",
      {"A": "Baiting usa uma isca, como um pendrive infectado deixado à vista.",
       "B": "Phishing é a fraude por mensagem eletrônica para obter dados ou induzir ações.",
       "C": "Smishing é phishing por SMS.",
       "D": "Correta. Seguir pessoa autorizada para entrar em área restrita.",
       "E": "Honeytrap usa sedução ou relação afetiva para manipular a vítima."},
      "Engenharia social: métodos físicos e digitais"),

    q(53, "Reconhecimento por fontes abertas (OSINT): theHarvester",
      "O reconhecimento é uma tática adversária que consiste em coletar informação do sistema-alvo de forma ativa ou passiva para auxiliar nas demais fases de um ataque. Uma ferramenta simples e poderosa pode auxiliar as atividades de avaliação de um red team ou de um teste de penetração, realizando investigação e inteligência com fontes abertas (OSINT - Open Source Intelligence) para ajudar na coleta de informações de um domínio, como nomes, e-mails, IP, subdomínios e URL, usando recursos públicos.\n\nEssa ferramenta é a",
      {"A": "ghidra", "B": "hashcat", "C": "steghide", "D": "setoolkit", "E": "theHarvester"},
      "E",
      "O theHarvester coleta, em fontes públicas, nomes, e-mails, IPs, subdomínios e URLs ligados a um domínio, na fase de reconhecimento.",
      {"A": "Ghidra é ferramenta de engenharia reversa de binários.",
       "B": "Hashcat quebra hashes de senhas.",
       "C": "Steghide oculta e extrai dados por esteganografia.",
       "D": "SET (Social-Engineer Toolkit) automatiza ataques de engenharia social.",
       "E": "Correta. theHarvester faz OSINT de domínios."},
      "Ferramentas de teste de invasão por fase: reconhecimento (OSINT)"),

    q(54, "Defesa em profundidade: firewall proxy",
      "A estratégia de defesa em profundidade implica a implantação de camadas de segurança independentes. Essa estratégia é amplamente adotada na segurança do perímetro da rede de comunicação de dados, por meio da implantação de componentes de segurança. Um desses componentes opera no nível de aplicação como um intermediário na comunicação entre as aplicações das estações internas e os servidores externos, para proteger a privacidade e aplicar políticas corporativas de restrição de acesso a sítios externos.\n\nEsse componente de segurança é o",
      {"A": "firewall proxy", "B": "firewall com estado", "C": "gateway VPN", "D": "filtro de pacotes", "E": "intrusion detection system"},
      "A",
      "O firewall proxy (gateway de aplicação) intermedeia as conexões na camada de aplicação: o cliente fala com o proxy, que fala com o servidor externo, permitindo filtrar conteúdo e aplicar políticas de acesso a sítios.",
      {"A": "Correta. Atua na camada de aplicação como intermediário.",
       "B": "O firewall com estado acompanha conexões nas camadas de rede e transporte, sem intermediar a aplicação.",
       "C": "O gateway VPN cria túneis cifrados entre redes ou usuários.",
       "D": "O filtro de pacotes decide por cabeçalhos de rede e transporte, sem estado de aplicação.",
       "E": "O IDS detecta e alerta; não intermedeia a comunicação."},
      "Componentes de segurança de perímetro: filtro de pacotes, firewall com estado, proxy, VPN e IDS"),

    q(55, "OWASP Top 10 (2021): falhas criptográficas",
      "O OWASP Top 10 apresenta as categorias de riscos de segurança mais críticos de aplicações Web, verificadas durante um certo período de avaliação e serve como um guia para profissionais de segurança e desenvolvedores de sistemas. Num dos cenários de ataque apresentados na publicação de 2021, um invasor monitora uma aplicação Web que não usa nem força o uso do TLS (Transport Layer Security), o que possibilita que um invasor monitore o tráfego de rede (por exemplo, em uma rede sem fio insegura), intercepte solicitações e roube o cookie de sessão do usuário.\n\nEsse cenário de ataque é apontado na categoria de risco de segurança",
      {"A": "Injection", "B": "Cryptographic Failures", "C": "Broken Access Control", "D": "Server Side Request Forgery", "E": "Vulnerable and Outdated Components"},
      "B",
      "Dados em trânsito sem TLS são falha de proteção criptográfica, categoria A02:2021 (Cryptographic Failures), que traz esse cenário de roubo de cookie de sessão.",
      {"A": "Injection trata de dados não confiáveis interpretados como comandos.",
       "B": "Correta. A02:2021, Cryptographic Failures: falta de TLS expõe dados em trânsito.",
       "C": "Broken Access Control trata de violação de permissões.",
       "D": "SSRF faz o servidor buscar recursos em destino indevido.",
       "E": "Componentes vulneráveis tratam de bibliotecas e softwares desatualizados."},
      "OWASP Top 10 2021, A02 (Cryptographic Failures)"),

    q(57, "IEEE 802.1X: protocolo entre suplicante e autenticador",
      "O padrão IEEE 802.1X fornece um controle de acesso à rede de comunicação de dados, através de um mecanismo de autenticação que envolve três partes: o suplicante, o autenticador e o servidor de autenticação. Durante o processo de autenticação, a entidade que deseja acessar a rede (suplicante) interage diretamente com a entidade que fornece o acesso à rede (autenticador). O autenticador interage diretamente com a entidade que decide se o suplicante pode ou não acessar a rede (servidor de autenticação).\n\nO protocolo de comunicação utilizado pelo suplicante para interagir com o autenticador durante o processo de autenticação é o",
      {"A": "EAP", "B": "SAML", "C": "LDAP", "D": "OAuth2", "E": "RADIUS"},
      "A",
      "Entre suplicante e autenticador, o 802.1X usa o EAP encapsulado em quadros de enlace (EAPOL). Entre autenticador e servidor de autenticação, o EAP segue normalmente dentro do RADIUS.",
      {"A": "Correta. EAP (EAPOL) entre suplicante e autenticador.",
       "B": "SAML é padrão de federação de identidade na web.",
       "C": "LDAP é protocolo de acesso a diretórios.",
       "D": "OAuth 2.0 é protocolo de autorização delegada para aplicações.",
       "E": "RADIUS é usado entre o autenticador e o servidor de autenticação, não pelo suplicante."},
      "IEEE 802.1X: EAPOL, autenticador e servidor RADIUS"),

    q(58, "CIS Controls v8: defesas contra malware",
      "Os Controles CIS (Center for Internet Security) refletem o consenso de uma comunidade internacional de indivíduos e instituições voluntários sobre importantes controles de segurança. O Controle CIS de defesas de malware visa impedir ou controlar a instalação, disseminação e execução de aplicações, códigos ou scripts maliciosos em ativos corporativos.\n\nUma das medidas de segurança definidas para a implantação desse controle é",
      {"A": "exigir MFA para aplicações expostas externamente.", "B": "estabelecer e manter um inventário de contas de serviço.",
       "C": "definir e manter o controle de acesso baseado em funções.", "D": "desabilitar a execução e reprodução automática para mídias removíveis.",
       "E": "restringir privilégios de administrador a contas de administrador dedicadas."},
      "D",
      "O Controle 10 (Defesas contra Malware) inclui desabilitar a execução e a reprodução automáticas (autorun e autoplay) de mídias removíveis. As demais medidas pertencem aos controles de gestão de contas e de acesso.",
      {"A": "MFA para aplicações expostas é salvaguarda do controle de gestão de acesso.",
       "B": "Inventário de contas de serviço é do controle de gestão de contas.",
       "C": "Controle de acesso baseado em funções é do controle de gestão de acesso.",
       "D": "Correta. Desabilitar autorun e autoplay de mídias removíveis é salvaguarda do Controle 10.",
       "E": "Contas de administrador dedicadas é salvaguarda de gestão de contas."},
      "CIS Controls v8, Controle 10 (Malware Defenses)"),

    q(60, "TLS 1.3 versus TLS 1.2",
      "O Transport Layer Security (TLS) é um padrão de comunicação segura que criptografa e autentica a comunicação entre aplicativos e servidores para assegurar proteção de dados. As duas versões mais comuns ainda em uso hoje são o TLS 1.2 e o mais recente protocolo TLS 1.3. Existem várias diferenças importantes entre essas versões que melhoram a segurança, o desempenho e a privacidade.\n\nDentre as principais diferenças, verifica-se que o TLS 1.3 suporta",
      {"A": "apenas a cifragem AEAD com algoritmos fortes, como o AES-GCM e o Cha-Cha20-Poly1305.",
       "B": "apenas o handshake completo com dois round-trips, enquanto versões antigas suportam o handshake com um round-trip ou zero round-trip, com retomada da sessão.",
       "C": "opcionalmente a cifragem simétrica DES e 3DES, mas removeu os algoritmos MD5 e SHA-1.",
       "D": "opcionalmente o forward secrecy para trocas de chaves, usando Diffie-Hellman e Diffie-Hellman de curva elíptica.",
       "E": "opcionalmente trocas de chaves RSA estáticas, nas quais os servidores usam certificados com chaves RSA para criptografar chaves de sessão e trocá-las com clientes."},
      "A",
      "O TLS 1.3 só admite cifras AEAD (como AES-GCM e ChaCha20-Poly1305), torna obrigatório o sigilo futuro (troca de chaves Diffie-Hellman efêmera), removeu a troca RSA estática e cifras legadas, e reduziu o handshake a um round-trip, com opção de zero round-trip na retomada.",
      {"A": "Correta. Apenas cifras AEAD fortes.",
       "B": "É o contrário: o TLS 1.3 faz handshake em um round-trip e permite 0-RTT na retomada.",
       "C": "DES e 3DES foram removidos.",
       "D": "O sigilo futuro é obrigatório no TLS 1.3, não opcional.",
       "E": "A troca de chaves RSA estática foi removida."},
      "RFC 8446 (TLS 1.3)"),

    q(61, "CIS Benchmark RHEL 9: opções de montagem do /tmp",
      "Os Benchmarks CIS (Center for Internet Security) são recomendações de configurações técnicas para manter ou aumentar a segurança de uma tecnologia específica. Por exemplo, no CIS Red Hat Enterprise Linux 9 Benchmark v1.0.0, encontram-se recomendações de configuração técnica relevantes para o sistema RHEL 9. Dentre as recomendações para a configuração de sistemas de arquivos, os diretórios que são usados para funções de todo o sistema podem ser protegidos, ainda mais quando são colocados em partições separadas. Isso fornece proteção para exaustão de recursos e permite o uso de opções de montagem que são aplicáveis ao uso pretendido do diretório. Em particular, para o sistema de arquivos do /tmp, a recomendação é montá-lo em uma partição separada e usar opções de montagem para evitar três ameaças nesse sistema de arquivos:\n(1) criação de arquivos especiais de dispositivos de bloco ou de fluxo;\n(2) criação de arquivos com permissão de setuid;\n(3) execução de arquivos binários.\n\nRespectivamente, essas opções de montagem são",
      {"A": "nodev, nosuid e noexec", "B": "nodev, nosetuid e norun", "C": "nodev, nosetuid e noexec",
       "D": "nospecdev, nosuid e nofork", "E": "nospecdev, nosetuid e norun"},
      "A",
      "As opções de montagem do Linux são nodev (não interpreta arquivos de dispositivo), nosuid (ignora os bits setuid e setgid) e noexec (impede a execução de binários).",
      {"A": "Correta. nodev, nosuid e noexec.",
       "B": "\"nosetuid\" e \"norun\" não existem como opções de montagem.",
       "C": "\"nosetuid\" não existe; a opção é nosuid.",
       "D": "\"nospecdev\" e \"nofork\" não existem.",
       "E": "Nenhuma das três opções existe."},
      "CIS Red Hat Enterprise Linux 9 Benchmark; opções de montagem do mount (nodev, nosuid, noexec)"),

    q(62, "CIS Controls v8: grupos de implementação",
      "Os Controles CIS (Center for Internet Security) refletem o conhecimento combinado de inúmeros especialistas de várias áreas de segurança e de vários setores, que compartilham percepções sobre ataques e invasores, identificam as causas básicas e as traduzem em classes de ação defensivas. A versão 8 dos Controles CIS apresenta Grupos de Implementação (IG, sigla em inglês) de Controles CIS, e cada IG identifica um subconjunto dos Controles CIS que a comunidade avaliou amplamente para serem aplicáveis a uma empresa com um perfil de risco e recursos semelhantes para implementação. Dentre esses IG, um deles é recomendado para uma empresa que emprega especialistas em segurança especializados nas diferentes facetas da segurança cibernética (por exemplo, gestão de riscos, teste de invasão, segurança de aplicações) e na qual os ativos e os dados contêm informações ou funções confidenciais que estão sujeitas à supervisão regulatória e de conformidade, o que obriga a empresa a abordar a disponibilidade dos serviços e a confidencialidade e integridade dos dados sensíveis.\n\nEsse Grupo de Implementação de Controle CIS é o",
      {"A": "IG1", "B": "IG2", "C": "IG3", "D": "IG4", "E": "IG5"},
      "C",
      "Os CIS Controls v8 têm três grupos: IG1 (higiene cibernética básica, empresas pequenas), IG2 (equipe de TI com responsabilidades de segurança) e IG3 (especialistas em segurança, dados sensíveis sob supervisão regulatória).",
      {"A": "IG1 é a higiene básica, para empresas com poucos recursos e pouca especialização.",
       "B": "IG2 é para empresas com equipe de TI que gere a segurança, mas sem especialistas por faceta.",
       "C": "Correta. IG3: especialistas e dados sensíveis sob regulação.",
       "D": "Não existe IG4 nos CIS Controls v8.",
       "E": "Não existe IG5."},
      "CIS Controls v8, Implementation Groups (IG1, IG2, IG3)"),

    q(63, "CIS Benchmark Windows Server: comprimento mínimo de senha",
      "Conforme descrito no documento CIS Microsoft Windows Server 2019 Standalone Benchmark v1.0.0, os usuários devem ser educados sobre a seleção e a manutenção adequadas de senhas pessoais, especialmente com relação ao comprimento. Os tipos de ataques de senha incluem ataques de dicionário (que tentam usar palavras e frases comuns) e ataques de força bruta (que tentam todas as combinações possíveis de caracteres). Além disso, os invasores, às vezes, tentam obter o banco de dados de contas para que possam usar ferramentas para descobrir as contas e as senhas.\n\nSegundo esse benchmark, a recomendação para o tamanho das senhas no ambiente corporativo é de quantos caracteres?",
      {"A": "6", "B": "8", "C": "10", "D": "12", "E": "14 ou mais"},
      "E",
      "O CIS Benchmark recomenda configurar o comprimento mínimo de senha em 14 caracteres ou mais.",
      {"A": "6 caracteres está muito abaixo da recomendação.",
       "B": "8 caracteres é padrão comum, mas abaixo do recomendado pelo benchmark.",
       "C": "10 caracteres também fica abaixo da recomendação.",
       "D": "12 caracteres ainda não atinge o mínimo recomendado.",
       "E": "Correta. 14 ou mais caracteres."},
      "CIS Microsoft Windows Server 2019 Benchmark, política de senha (Minimum password length)"),

    q(64, "Mecanismos de integridade: resumo de mensagem (hash)",
      "A implementação dos controles de segurança da informação é realizada com os mecanismos de segurança. Pode-se usar um método ou processo para assegurar a integridade de uma unidade de dados ou de um fluxo de unidade de dados, produzindo um código de verificação de integridade representado por um bloco de bits de tamanho fixo.\n\nEsse bloco é conhecido como",
      {"A": "marca d'água", "B": "certificado digital", "C": "carimbo de tempo", "D": "valor de enchimento", "E": "resumo de mensagem"},
      "E",
      "Uma função de hash produz, a partir de dados de qualquer tamanho, um resumo (digest) de tamanho fixo, usado para verificar a integridade.",
      {"A": "Marca d'água incorpora marca de autoria ou identificação ao conteúdo.",
       "B": "Certificado digital vincula uma chave pública a um titular.",
       "C": "Carimbo de tempo atesta o momento em que um dado existia.",
       "D": "Enchimento (padding) completa blocos para cifragem.",
       "E": "Correta. Resumo de mensagem (hash) de tamanho fixo."},
      "Mecanismos de segurança: funções de resumo (hash) para integridade"),

    q(65, "FIRST CSIRT Services Framework: gestão de incidentes",
      "Um CSIRT (Computer Security Incident Response Team) é capaz não apenas de coletar e avaliar relatórios de incidentes de segurança da informação, mas também de analisar dados relevantes e executar análises técnicas detalhadas do incidente em si e de quaisquer artefatos usados. A partir dessa análise, a mitigação e as etapas para se recuperar do incidente podem ser recomendadas.\n\nDe acordo com o FIRST CSIRT Services Framework, o serviço de mitigação e recuperação está definido para a área de serviço de",
      {"A": "Consciência Situacional", "B": "Transferência de Conhecimento", "C": "Gestão de Vulnerabilidade",
       "D": "Gestão de Eventos de Segurança da Informação", "E": "Gestão de Incidentes de Segurança da Informação"},
      "E",
      "No FIRST CSIRT Services Framework, a área de Gestão de Incidentes de Segurança da Informação reúne recebimento e análise de incidentes, análise de artefatos, coordenação e o serviço de mitigação e recuperação.",
      {"A": "Consciência situacional trata de coleta e compartilhamento de informação sobre o ambiente de ameaças.",
       "B": "Transferência de conhecimento trata de capacitação e conscientização.",
       "C": "Gestão de vulnerabilidades trata de descoberta, coordenação e divulgação de vulnerabilidades.",
       "D": "Gestão de eventos trata do monitoramento e da detecção de eventos.",
       "E": "Correta. Mitigação e recuperação estão na área de gestão de incidentes."},
      "FIRST CSIRT Services Framework (áreas de serviço)"),

    q(66, "MITRE ATT&CK: tática de evasão de defesa",
      "A taxonomia das táticas, técnicas e subtécnicas adversárias proposta pela MITRE ATT&CK® estabelece uma linguagem comum para compartilhar informações sobre ameaças cibernéticas e para colaborar na prevenção de ameaças.\n\nUm exemplo de técnica da tática de evasão de defesa da matriz para empresas da MITRE ATT&CK® é",
      {"A": "criar conta.", "B": "usar força bruta.", "C": "ocultar artefatos.", "D": "coletar informações do host da vítima.",
       "E": "criar e modificar processos do sistema."},
      "C",
      "Ocultar artefatos (Hide Artifacts) é técnica da tática Defense Evasion: esconder arquivos, contas ou processos para não ser detectado.",
      {"A": "Criar conta (Create Account) é técnica de persistência.",
       "B": "Força bruta (Brute Force) é técnica de acesso a credenciais.",
       "C": "Correta. Hide Artifacts pertence à evasão de defesa.",
       "D": "Coletar informações do host da vítima é técnica de reconhecimento.",
       "E": "Criar ou modificar processos do sistema é técnica de persistência e escalada de privilégio."},
      "MITRE ATT&CK Enterprise Matrix: táticas e técnicas"),

    q(67, "CWE Top 25 (2023): SSRF",
      "O Common Weakness Enumeration (CWE) é uma base de conhecimento sobre fraquezas comuns em hardware e software que, sob certas circunstâncias, podem contribuir para a introdução de vulnerabilidades. O CWE Top 25 de 2023 demonstra as fraquezas de software mais comuns e impactantes atualmente. Dentre essas 25 fraquezas, destaca-se uma na qual o servidor web recebe uma URL e recupera o conteúdo dessa URL, mas não garante suficientemente que a solicitação seja enviada ao destino esperado, permitindo que o servidor seja usado como um proxy para realizar a varredura de portas de hosts em redes internas.\n\nEssa fraqueza é listada no CWE como",
      {"A": "SSRF", "B": "CSRF", "C": "Out-of-bounds read", "D": "Missing Authorization", "E": "Deserialization of Untrusted Data"},
      "A",
      "Server-Side Request Forgery (CWE-918): o servidor busca uma URL fornecida pelo usuário sem validar o destino e pode ser usado para alcançar redes internas.",
      {"A": "Correta. SSRF: o servidor faz requisições a destinos não validados.",
       "B": "CSRF faz o navegador da vítima enviar requisição não desejada a um site em que ela está autenticada.",
       "C": "Out-of-bounds read é leitura fora dos limites de memória.",
       "D": "Missing authorization é a falta de verificação de permissão.",
       "E": "Desserialização insegura processa objetos não confiáveis."},
      "CWE Top 25 (2023): CWE-918 (SSRF)"),

    q(68, "CVSS 4.0: grupos de métricas",
      "O Common Vulnerability Scoring System (CVSS) é um framework aberto para comunicar as características e a gravidade das vulnerabilidades de sistemas que propõe uma maneira de capturar as principais características de uma vulnerabilidade e de produzir uma pontuação numérica que reflete sua gravidade e pode ser traduzida em uma representação qualitativa.\n\nOs quatro grupos de métricas definidos no CVSS versão 4.0 são:",
      {"A": "Base, Threat, Temporal e Supplemental", "B": "Base, Threat, Environmental e Temporal",
       "C": "Base, Threat, Environmental e Supplemental", "D": "Base, Temporal, Environmental e Supplemental",
       "E": "Threat, Temporal, Environmental e Supplemental"},
      "C",
      "O CVSS 4.0 tem quatro grupos: Base, Threat, Environmental e Supplemental. O antigo grupo Temporal da versão 3.1 deu lugar ao Threat.",
      {"A": "Temporal não existe no CVSS 4.0, e falta o Environmental.",
       "B": "Temporal não existe no CVSS 4.0, e falta o Supplemental.",
       "C": "Correta. Base, Threat, Environmental e Supplemental.",
       "D": "Temporal foi substituído por Threat.",
       "E": "Falta o grupo Base, e Temporal não existe no 4.0."},
      "FIRST, CVSS v4.0 Specification"),

    q(69, "ISO/IEC 27002:2022: atributo domínios de segurança",
      "A norma ABNT NBR ISO/IEC 27002:2022 organiza os controles de segurança em diferentes categorias (ou temas), e cada controle está associado a cinco atributos com valores de atributo correspondentes. Dentre esses atributos, o de domínios de segurança é usado para visualizar controles na perspectiva de quatro domínios de segurança da informação.\n\nOs valores desse atributo consistem em:",
      {"A": "Confidencialidade, Integridade, Disponibilidade e Resiliência", "B": "Governança, Defesa, Continuidade e Segurança_física",
       "C": "Governança, Confidencialidade, Integridade e Disponibilidade", "D": "Governança_e_Ecossistema, Proteção, Defesa e Resiliência",
       "E": "Governança_e_Ecossistema, Proteção, Defesa e Segurança_física"},
      "D",
      "A 27002:2022 usa cinco atributos: tipo de controle, propriedades de segurança da informação, conceitos de segurança cibernética, capacidades operacionais e domínios de segurança. Os domínios são Governança_e_Ecossistema, Proteção, Defesa e Resiliência.",
      {"A": "Confidencialidade, integridade e disponibilidade são valores do atributo \"propriedades de segurança da informação\".",
       "B": "Mistura valores inexistentes; segurança física é tema de controles, não domínio.",
       "C": "Mistura governança com valores de outro atributo.",
       "D": "Correta. Governança_e_Ecossistema, Proteção, Defesa e Resiliência.",
       "E": "Segurança_física não é valor do atributo domínios de segurança; o quarto é Resiliência."},
      "ABNT NBR ISO/IEC 27002:2022, atributos dos controles (domínios de segurança)"),

    q(70, "ISO/IEC 27001:2022: melhoria do SGSI",
      "Um Sistema de Gestão da Segurança da Informação (SGSI) deve ser integrado aos processos da organização e à estrutura de administração global para que a segurança da informação seja considerada no projeto dos processos, sistemas de informação e controles. A organização deve melhorar continuamente a pertinência, a adequação e a eficácia do SGSI. A norma ABNT NBR ISO/IEC 27001:2022 define vários itens que fazem parte da melhoria do SGSI.\n\nDentre esses itens, encontra-se a(o)",
      {"A": "auditoria interna", "B": "análise crítica pela direção", "C": "não conformidade e ação corretiva",
       "D": "monitoramento, a medição, a análise e a avaliação", "E": "tratamento de riscos de segurança da informação"},
      "C",
      "A cláusula 10 (Melhoria) da 27001:2022 tem dois itens: melhoria contínua e não conformidade e ação corretiva.",
      {"A": "Auditoria interna é item da cláusula 9 (Avaliação de desempenho).",
       "B": "Análise crítica pela direção também está na cláusula 9.",
       "C": "Correta. Não conformidade e ação corretiva é item da cláusula 10 (Melhoria).",
       "D": "Monitoramento, medição, análise e avaliação estão na cláusula 9.",
       "E": "Tratamento de riscos está nas cláusulas 6 (Planejamento) e 8 (Operação)."},
      "ABNT NBR ISO/IEC 27001:2022, cláusulas 9 e 10"),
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
    sys.path.insert(0, os.path.join(BASE, "dados", "cesgranrio_provas"))
    from analise_gabaritos_cesgranrio import segmentos_bndes
    segs, _ = segmentos_bndes()
    assert segs[2]["nome"].startswith("Prova 2")
    oficial = {36 + i: r for i, r in enumerate(segs[2]["respostas"])}
    for item in QUESTOES:
        n = int(item["id"].rsplit("_", 1)[1])
        assert oficial[n] == item["correct"], f"{item['id']}: {item['correct']} x oficial {oficial[n]}"


def main():
    with open(ARQ, encoding="utf-8") as f:
        banco = json.load(f)
    backup = os.path.join(BASE, f"questions.backup_{date.today():%Y%m%d}_antes_lote_b5a.json")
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
    print(f"Lote B5a (Cibersegurança, BNDES 2024): {len(QUESTOES)} questões (banco: {len(restantes)} -> {len(banco_novo)})")
    print(f"Backup: {os.path.basename(backup)}")


if __name__ == "__main__":
    main()
