"""Fase E do PLANO_MODO_CESGRANRIO.md: apostila de Segurança da Informação.

1. Correções da releitura de 02/12/2026: a ISO/IEC 27001 não é a "única" norma certificável da família
   (a ISO/IEC 27701 também é); a edição de 2022 da 27001 não traz o PDCA no texto; rootkit não é só de
   kernel; JWT pode ser assinado por HMAC e o payload de um JWS não é cifrado; Diffie-Hellman sem
   autenticação sofre ataque do intermediário; TLS 1.3 (RFC 8446) só com cifras AEAD e sem troca RSA
   estática, com a ressalva do sigilo futuro no modo só PSK e no 0-RTT; LGPD, art. 12 (anonimização
   revertida); opções de tratamento de risco da ISO 31000:2018 ao lado das quatro clássicas da 27005.
2. Acréscimos guiados pelas 37 questões reais da Cesgranrio no banco (BNDES 2024): cláusulas da 27001:2022,
   atributos da 27002:2022, ISO/IEC 29100, ISO 22301 cláusula 8, fases da ISO/IEC 27035-1, FIRST CSIRT
   Services Framework, SOAR, CVSS 4.0, CWE e NVD, NIST CSF 2.0, CIS Controls v8, MITRE ATT&CK, taxonomia
   X.800, ataques de rede local, 802.1X e a seção "Como a Cesgranrio cobra".
Idempotente. Relatório: dados/auditoria_apostilas/28_seguranca_cesgranrio.md
Uso (na pasta do app): python dados/auditoria_apostilas/aplicar_28_seguranca_cesgranrio.py
"""
import json
import os
import shutil
import sys

APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARQ = os.path.join(APP, "apostilas_conteudo.json")
BACKUP = os.path.join(APP, "apostilas_conteudo.backup_20261202_antes_seguranca.json")
dados = json.load(open(ARQ, encoding="utf-8"))
ap = next(a for a in dados if a["title"] == "Manual: Segurança da Informação")
S = ap["sections"]

if any(s["title"].startswith("20. Como a Cesgranrio") for s in S):
    print("Apostila de Segurança da Informação já atualizada para a Cesgranrio; nada a fazer.")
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


# ------------------------------------------------------------ 1. ISO 27001 e 27002
s1 = sec("1. Princípios")
b = bul(s1, "ABNT NBR ISO/IEC 27001:2022")
b[1] = ("Especifica os requisitos para estabelecer, implementar, manter e melhorar continuamente um Sistema de Gestão de Segurança da Informação (SGSI). "
        "Segue a estrutura comum das normas de sistema de gestão, com requisitos nas cláusulas 4 a 10: 4 Contexto da organização; 5 Liderança; 6 Planejamento; 7 Apoio; 8 Operação; 9 Avaliação de desempenho; 10 Melhoria. "
        "A cláusula 10 tem dois itens: 10.1 melhoria contínua e 10.2 não conformidade e ação corretiva. "
        "O Anexo A lista os 93 controles (os mesmos da 27002:2022), e a organização elabora a Declaração de Aplicabilidade (SoA), justificando inclusões e exclusões. "
        "A Emenda 1:2024 acrescentou a mudança climática à análise de contexto (4.1 e 4.2). "
        "Desde a edição de 2013, o texto não menciona o ciclo PDCA, mas a lógica permanece (planejar na 6, executar na 8, verificar na 9, agir na 10), e a Cesgranrio tratou a norma como calcada no PDCA (BNDES 2024, Cibersegurança, questão 41).")
b = bul(s1, "ABNT NBR ISO/IEC 27002:2022")
b[1] = ("Guia de orientação com 93 controles em 4 temas: 5 Organizacionais (37 controles); 6 Pessoas (8); 7 Físicos (14); 8 Tecnológicos (34). "
        "Cada controle recebe cinco atributos: tipo de controle (preventivo, detectivo, corretivo); propriedades de segurança da informação (confidencialidade, integridade, disponibilidade); "
        "conceitos de segurança cibernética (identificar, proteger, detectar, responder, recuperar); capacidades operacionais (governança, gestão de ativos, gestão de identidade e acesso e outras); "
        "e domínios de segurança (Governança_e_Ecossistema, Proteção, Defesa e Resiliência). "
        "Controles novos na edição de 2022: inteligência de ameaças (5.7), segurança no uso de serviços em nuvem (5.23), prontidão de TIC para a continuidade (5.30), monitoramento da segurança física (7.4), "
        "gestão de configuração (8.9), exclusão de informação (8.10), mascaramento de dados (8.11), prevenção de vazamento de dados (8.12), atividades de monitoramento (8.16), filtragem da web (8.23) e codificação segura (8.28).")
s1["tip"] = ["Alerta de Prova - ISO 27001 versus ISO 27002",
             "A ISO/IEC 27001 traz REQUISITOS e é a norma certificável do SGSI. A ISO/IEC 27002 é código de práticas, com DIRETRIZES para os controles do Anexo A, e não certifica ninguém. "
             "Evite a frase 'única norma certificável da família': a ISO/IEC 27701 (privacidade) também é certificável."]

# ------------------------------------------------------------ 3. Assimétrica e hash
s3 = sec("3. Criptografia Assimétrica")
b = bul(s3, "Algoritmos Assimétricos Principais")
b[1] = trocar(b[1], "Diffie-Hellman (protocolo seguro para troca e estabelecimento de uma chave simétrica de sessão através de canal inseguro sem transmitir o segredo).",
              "Diffie-Hellman (protocolo de acordo de chaves que estabelece uma chave simétrica de sessão sobre canal inseguro sem transmitir o segredo; sem autenticação das partes, é vulnerável ao ataque do intermediário, por isso o TLS autentica a troca com certificados).")
b = bul(s3, "Funções Hash Criptográficas")
b[1] = trocar(b[1], "3. Resistência a Colisões (computacionalmente inviável encontrar duas entradas distintas X e Y tais que Hash(X) = Hash(Y)).",
              "3. Resistência à segunda pré-imagem (dada uma entrada X, é inviável achar outra Y com o mesmo hash); 4. Resistência a Colisões (computacionalmente inviável encontrar quaisquer duas entradas distintas X e Y tais que Hash(X) = Hash(Y)). "
              "Hash sozinho dá integridade contra erro acidental; contra alteração intencional, o resumo precisa ser protegido (assinatura digital ou HMAC, que usa chave secreta).")

# ------------------------------------------------------------ 5. Controle de acesso
s5 = sec("5. Controle de Acesso")
b = bul(s5, "Protocolos de Federação")
b[1] = trocar(b[1], "JWT (JSON Web Tokens - tokens compactos e autocontidos assinados digitalmente, estruturados em três partes separadas por pontos: Header.Payload.Signature).",
              "JWT (JSON Web Tokens - tokens compactos e autocontidos; na forma assinada (JWS), têm três partes em Base64url separadas por pontos: Header.Payload.Signature, e a assinatura pode ser HMAC com chave secreta ou algoritmo assimétrico como RSA ou ECDSA. "
              "O payload de um JWS é apenas codificado, não cifrado: qualquer um que tenha o token lê o conteúdo; para sigilo, usa-se JWE).")

# ------------------------------------------------------------ 6. Redes
s6 = sec("6. Segurança de Redes")
b = bul(s6, "Gerações e Tipos de Firewalls")
b[1] = b[1] + (" Proxy reverso: fica diante dos servidores (e não dos usuários), recebe as requisições externas e as repassa aos servidores internos, escondendo-os e permitindo terminação TLS, balanceamento de carga e cache; um WAF costuma operar nessa posição.")
b = bul(s6, "Protocolo TLS 1.3")
b[1] = ("Protocolo de segurança da camada de transporte que protege o HTTPS (RFC 8446). Em relação ao TLS 1.2, o TLS 1.3 admite apenas cifras AEAD (AES-GCM, ChaCha20-Poly1305 e AES-CCM), "
        "removeu a troca de chaves RSA estática e o Diffie-Hellman estático, as cifras em modo CBC, RC4, SHA-1 e MD5, a compressão e a renegociação, cifra o certificado do servidor dentro do handshake "
        "e reduziu o handshake completo a 1 RTT (0-RTT na retomada). O sigilo futuro (Perfect Forward Secrecy) vem da troca efêmera (ECDHE ou DHE), obrigatória salvo no modo só com chave pré-compartilhada (PSK); "
        "os dados enviados em 0-RTT não têm sigilo futuro e podem ser reenviados (replay).")
s6["bullets"].append(
    ["IEEE 802.1X (Controle de Acesso à Rede por Porta)",
     "Três papéis: suplicante (o dispositivo que pede acesso), autenticador (o switch ou o ponto de acesso sem fio) e servidor de autenticação (em geral RADIUS). "
     "Entre suplicante e autenticador trafega o EAP encapsulado em quadros de enlace (EAPOL); entre autenticador e servidor, o EAP vai dentro do RADIUS. Até a autenticação terminar, a porta só deixa passar EAPOL. "
     "Na prova do BNDES 2024 (questão 57), RADIUS era o distrator para quem confunde os dois trechos."])

# ------------------------------------------------------------ 7. Malwares
s7 = sec("7. Ameaças Cibernéticas")
b = bul(s7, "Taxonomia dos Malwares")
b[1] = trocar(b[1], "Rootkit: Conjunto de ferramentas complexas que se oculta nas camadas mais profundas do sistema operacional (Kernel) para manter acesso privilegiado furtivo;",
              "Rootkit: Conjunto de programas e técnicas que esconde e assegura a presença de um invasor ou de outro código malicioso no sistema comprometido, podendo atuar em modo usuário ou no núcleo (kernel); Backdoor: programa que permite o retorno do invasor por serviços criados ou modificados para esse fim; Bot: código que permite controle remoto da máquina, que passa a integrar uma botnet;")
s7["bullets"].append(
    ["Golpes e Vetores Cobrados pela Cesgranrio",
     "Cavalo de troia como meio de instalar spyware: o usuário executa o programa por interesse e ele age em silêncio, sem precisar se replicar (BNDES 2024, Cibersegurança, questão 36). "
     "Formjacking: JavaScript malicioso injetado em páginas de pagamento para capturar dados de cartão digitados nos formulários (questão 51). "
     "Tailgating (ou piggybacking): engenharia social física em que o invasor entra em área restrita seguindo uma pessoa autorizada (questão 52). "
     "OSINT: reconhecimento passivo em fontes abertas, por exemplo com o theHarvester, que coleta e-mails, nomes e subdomínios (questão 53)."])

# ------------------------------------------------------------ 9. LGPD
s9 = sec("9. Lei Geral")
s9["bullets"].append(
    ["ABNT NBR ISO/IEC 29100:2020 (Estrutura de Privacidade)",
     "Define os atores (titular dos dados pessoais, controlador, operador e terceiro) e onze princípios de privacidade: consentimento e escolha; legitimidade e especificação de propósito; limitação da coleta; minimização de dados; "
     "limitação de uso, retenção e divulgação; precisão e qualidade; abertura, transparência e notificação; acesso e participação individual; responsabilização; segurança da informação; conformidade com a privacidade. "
     "O princípio de acesso e participação individual permite ao titular questionar a exatidão e a integridade dos dados e obter correção ou remoção (BNDES 2024, Cibersegurança, questão 42)."])

# ------------------------------------------------------------ 10. Armadilhas
s10 = sec("10. Armadilhas")
b = bul(s10, "Pegadinha 9")
b[1] = ("Se a anonimização é irreversível por meios técnicos razoáveis, a LGPD deixa de se aplicar ao dado. Pelo art. 12, o dado anonimizado volta a ser considerado pessoal quando o processo de anonimização for revertido "
        "utilizando exclusivamente meios próprios, ou quando, com esforços razoáveis, puder ser revertido.")

# ------------------------------------------------------------ 11. Riscos
s11 = sec("11. Gestão de Riscos")
b = bul(s11, "Opções de tratamento de riscos")
b[0] = "Opções de tratamento de riscos (ISO/IEC 27005 e ISO 31000)"
b[1] = ("As quatro opções clássicas das edições de 2011 e 2018 da ISO/IEC 27005, ainda as mais cobradas: modificação (mitigar, reduzindo probabilidade ou impacto com controles), retenção (aceitar por decisão informada), "
        "evitação (eliminar a atividade que gera o risco) e compartilhamento (transferir parte do risco, por exemplo com seguro ou terceirização). "
        "A ISO 31000:2018 (6.5.2) detalha mais: evitar o risco, assumir ou aumentar o risco para buscar uma oportunidade, remover a fonte de risco, mudar a probabilidade, mudar as consequências, compartilhar e reter. "
        "A edição de 2022 da 27005 (ABNT NBR ISO/IEC 27005:2023) se alinha à ISO 31000 (conferir a redação no texto da ABNT). Risco residual é o que resta após o tratamento.")
s11["bullets"].insert(3, [
    "Termos e abordagens da ISO/IEC 27005:2022",
     "Vulnerabilidade é a fraqueza de um ativo ou controle que pode ser explorada por uma ameaça, levando a um evento com consequência negativa (BNDES 2024, Cibersegurança, questão 43, em que as demais alternativas traziam as definições de ameaça, evento, fonte de risco e incidente). "
     "Ameaça é a causa potencial de um incidente indesejado. A edição de 2022 descreve duas abordagens para identificar riscos: baseada em eventos (cenários estratégicos, a partir das fontes de risco) e baseada em ativos (ameaças e vulnerabilidades de cada ativo)."])

# ------------------------------------------------------------ 12. Continuidade
s12 = sec("12. Continuidade")
s12["bullets"].insert(1, [
    "ISO 22301, cláusula 8 (Operação)",
    "Seis subcláusulas, que a ISO 22313 detalha como elementos da gestão de continuidade: 8.1 planejamento e controle operacional; 8.2 análise de impacto nos negócios e avaliação de riscos; 8.3 estratégias e soluções de continuidade; "
    "8.4 planos e procedimentos de continuidade; 8.5 programa de exercícios; 8.6 avaliação da documentação e das capacidades de continuidade. "
    "É a BIA com a avaliação de riscos que fornece os parâmetros para escolher estratégias e soluções (BNDES 2024, Cibersegurança, questão 44, em que as outras subcláusulas eram os distratores). "
    "A introdução da norma agrupa os benefícios do SGCN por perspectiva (de negócio, financeira, das partes interessadas e de processos internos); na de processos internos está melhorar a capacidade de permanecer eficaz durante disrupções (questão 46)."])

# ------------------------------------------------------------ 13. Incidentes
s13 = sec("13. Gestão de Incidentes")
b = bul(s13, "ISO/IEC 27035-1:2023")
b[1] = ("Princípios e processo de gestão de incidentes de segurança da informação, em cinco fases: planejar e preparar; detectar e reportar; avaliar e decidir; responder; aprender as lições. "
        "É na fase de resposta que, se o incidente excede os limites da equipe de resposta, se invocam o plano de continuidade de negócios ou o plano de recuperação de desastres (BNDES 2024, Cibersegurança, questão 45).")
s13["bullets"].append(
    ["FIRST CSIRT Services Framework",
     "Organiza os serviços de um CSIRT em cinco áreas: gestão de eventos de segurança da informação; gestão de incidentes de segurança da informação; gestão de vulnerabilidades; consciência situacional; transferência de conhecimento. "
     "Recebimento e análise de incidentes, análise de artefatos, coordenação e o serviço de mitigação e recuperação ficam na gestão de incidentes (questão 65)."])

# ------------------------------------------------------------ 15. Operações
s15 = sec("15. Operações de Segurança")
s15["bullets"].insert(1, [
    "SOAR",
    "Security Orchestration, Automation and Response: integra as ferramentas do SOC e reúne três recursos: gestão de casos e fluxos de trabalho, automação de tarefas com playbooks e compartilhamento de informações sobre ameaças. "
    "O SIEM correlaciona e alerta; o SOAR orquestra e automatiza a resposta (BNDES 2024, Cibersegurança, questão 59)."])
b = bul(s15, "CVE e CVSS")
b[0] = "CVE, CWE, NVD e CVSS 4.0"
b[1] = ("CVE é o identificador público de uma vulnerabilidade específica. CWE é o catálogo de tipos de fraqueza (por exemplo, CWE-79 para XSS e CWE-918 para SSRF), mantido pelo MITRE, que publica a lista CWE Top 25. "
        "A NVD (National Vulnerability Database), do NIST, enriquece cada CVE com pontuação CVSS, CWE e produtos afetados (CPE). "
        "CVSS 4.0 (FIRST, 2023) tem quatro grupos de métricas: Base, Threat, Environmental e Supplemental; o grupo Threat substituiu o Temporal da versão 3.1, e a pontuação é nomeada pelos grupos usados (CVSS-B, CVSS-BT, CVSS-BE, CVSS-BTE). "
        "A escala qualitativa vai de 0,0 a 10,0: nenhuma (0,0), baixa (0,1 a 3,9), média (4,0 a 6,9), alta (7,0 a 8,9) e crítica (9,0 a 10,0). CVSS mede a severidade técnica, não o risco para a organização.")

# ------------------------------------------------------------ novas seções antes das referências
ref = S.pop()
assert ref["title"].startswith("18. Referências")

S.append({
    "title": "18. Frameworks de Mercado: NIST CSF 2.0, CIS Controls v8, MITRE ATT&CK e CIS Benchmarks",
    "content": "Além das normas ISO, a Cesgranrio cobra frameworks publicados por institutos e comunidades: dez das 37 questões reais de segurança do banco (BNDES 2024) tratam de NIST CSF, CIS, MITRE, CVSS, CWE, NVD ou FIRST.",
    "bullets": [
        ["NIST Cybersecurity Framework 2.0 (2024)",
         "Núcleo com seis funções: Governar (GV, nova na versão 2.0), Identificar (ID), Proteger (PR), Detectar (DE), Responder (RS) e Recuperar (RC), desdobradas em categorias e subcategorias. "
         "Perfis (atual e alvo) mostram a distância a percorrer. Níveis de implementação (tiers) descrevem o rigor da gestão de risco: 1 Parcial (irregular, reativa), 2 Informado pelo Risco (aprovado pela gestão, mas sem política em toda a organização), "
         "3 Repetível (práticas formalmente aprovadas e expressas como política, gestão em toda a organização) e 4 Adaptativo (adaptação contínua a ameaças e risco cibernético como parte da cultura organizacional). "
         "Tier não é nota de proteção: a questão 40 do BNDES 2024 punia quem achava que o tier 4 dispensa atualização."],
        ["CIS Controls v8",
         "18 controles e 153 salvaguardas, priorizados em três grupos de implementação: IG1 (higiene cibernética essencial, 56 salvaguardas, para organizações pequenas com pouca especialização), "
         "IG2 (inclui o IG1; equipe de TI com responsabilidades de segurança e várias unidades) e IG3 (inclui os dois anteriores; especialistas em segurança e dados sensíveis sob supervisão regulatória e de conformidade, questão 62). "
         "Exemplo de controle: o 10, Defesas contra Malware (questão 58)."],
        ["CIS Benchmarks",
         "Guias de configuração segura (hardening) por produto, como sistemas operacionais e servidores. A Cesgranrio cobrou recomendações concretas: opções de montagem do /tmp no Linux (nodev, nosuid, noexec, questão 61) "
         "e o comprimento mínimo de senha no Windows Server (questão 63)."],
        ["MITRE ATT&CK (Matriz Enterprise)",
         "Base de conhecimento de táticas (o objetivo do adversário), técnicas e subtécnicas (como ele atinge o objetivo). São 14 táticas: Reconhecimento, Desenvolvimento de Recursos, Acesso Inicial, Execução, Persistência, Escalada de Privilégios, "
         "Evasão de Defesa, Acesso a Credenciais, Descoberta, Movimento Lateral, Coleta, Comando e Controle, Exfiltração e Impacto. Ocultar artefatos (Hide Artifacts) é técnica de Evasão de Defesa (questão 66)."],
        ["Cyber Kill Chain (Lockheed Martin)",
         "Modelo linear de sete fases de uma intrusão: reconhecimento, armamento, entrega, exploração, instalação, comando e controle, e ações sobre os objetivos. O ATT&CK é mais granular e não impõe ordem entre as táticas."],
    ],
    "tip": ["Não Confunda os Níveis",
            "Tier do NIST CSF mede o rigor da gestão de risco; IG do CIS mede o tamanho e a maturidade da organização para escolher salvaguardas; tática do ATT&CK é o 'porquê' e técnica é o 'como'. Só existem IG1, IG2 e IG3, e só tiers de 1 a 4."],
})

S.append({
    "title": "19. Ataques, Serviços de Segurança (X.800) e Ameaças na Rede Local",
    "content": "A taxonomia clássica da recomendação ITU-T X.800 e da RFC 4949, usada por Stallings, separa ataques passivos e ativos e define os serviços de segurança. A Cesgranrio cobra essa taxonomia e também ataques concretos de rede local e de reconhecimento.",
    "bullets": [
        ["Ataques Passivos e Ativos",
         "Passivos: vazamento do conteúdo da mensagem e análise de tráfego; são difíceis de detectar, porque não alteram os dados, e a defesa é prevenir (cifrar). "
         "Ativos: disfarce (masquerade, uma entidade se passa por outra autorizada, questão 47), repetição (replay), modificação de mensagens e negação de serviço; são difíceis de prevenir, e a defesa é detectar e recuperar."],
        ["Serviços de Segurança (X.800)",
         "Autenticação (da entidade par e da origem dos dados), controle de acesso, confidencialidade dos dados, integridade dos dados e irretratabilidade (não repúdio), que impede o emissor ou o receptor de negar a mensagem (questão 56). "
         "Mecanismos implementam os serviços: cifração, assinatura digital, resumo (hash) para integridade (questão 64), troca de autenticação, preenchimento de tráfego e notarização."],
        ["Combinação de Mecanismos",
         "Para integridade, confidencialidade e autenticidade na mesma transmissão de R para J: R cifra com a própria chave privada (autoria), cifra o resultado com a chave pública de J (só J lê) e envia o hash da mensagem para conferência (questão 38)."],
        ["Varredura e Reconhecimento",
         "A varredura (scan) é, em geral, a primeira etapa com interação com os sistemas-alvo e aparece em quase todo ataque, por isso é o incidente mais notificado ao CERT.br (questão 37). "
         "Idle scan: varredura furtiva que usa um host zumbi com campo IP ID previsível, de modo que o alvo nunca vê o endereço real do atacante (questão 48)."],
        ["Ataques na Rede Local e Contramedidas",
         "ARP spoofing (envenenamento do cache ARP): o atacante associa o próprio MAC ao IP de outro host, como o gateway, e intercepta o tráfego; contramedida: inspeção dinâmica de ARP (DAI) no switch (questão 50). "
         "Servidor DHCP falso (rogue DHCP): entrega gateway ou DNS do atacante às vítimas; contramedida: DHCP snooping, que só aceita ofertas DHCP em portas confiáveis (questão 49). "
         "O 802.1X (seção 6) impede que um dispositivo não autenticado use a rede."],
    ],
    "tip": ["Passivo se Previne, Ativo se Detecta",
            "Ataque passivo não deixa rastro nos dados: previna com cifração. Ataque ativo altera ou cria fluxo: detecte e recupere. Disfarce é ativo; análise de tráfego é passiva, mesmo com o conteúdo cifrado."],
})

S.append({
    "title": "20. Como a Cesgranrio Cobra Segurança da Informação",
    "content": "O banco do simulado tem 37 questões reais da Cesgranrio sobre segurança, todas do BNDES 2024 (35 da prova de Cibersegurança e 2 da de Desenvolvimento). Distribuição: normas ISO e ABNT, 8; frameworks e bases de mercado (NIST, CIS, MITRE, CVSS, CWE, NVD, FIRST), 10; ataques, códigos maliciosos e engenharia social, 9; criptografia, serviços e protocolos, 5; arquitetura e operação (firewall, proxy reverso, SOAR, MFA e RBAC, OWASP), 5.",
    "bullets": [
        ["1. Contexto Longo, Pergunta pelo Nome",
         "Quase todas começam com um parágrafo que descreve uma técnica, um serviço ou um item de norma e terminam pedindo o nome: 'esse conjunto de tecnologias é conhecido como' (SOAR), 'essa categoria de códigos maliciosos' (formjacking), 'esse grupo de implementação' (IG3). "
         "Quem conhece a definição exata reconhece a alternativa; quem conhece só a sigla erra."],
        ["2. Norma pela Letra",
         "As questões de norma usam a terminologia da tradução da ABNT: definição de vulnerabilidade da 27005, nome das fases da 27035-1, valores do atributo domínios de segurança da 27002, subcláusulas da 22301, itens da cláusula 10 da 27001, princípios da 29100. "
         "Os distratores são outros termos da mesma norma (as demais fases, as outras subcláusulas), então decorar a lista completa compensa."],
        ["3. Versões Recentes e Troca Fina nos Distratores",
         "A banca cita a versão: CVSS 4.0, CWE Top 25 de 2023, CIS Controls v8, OWASP Top 10 de 2021, 27001 e 27002 de 2022. Na questão 68, todas as alternativas misturavam os grupos certos do CVSS 4.0 com o antigo Temporal; na 69, os distratores trocavam um só valor (Segurança_física no lugar de Resiliência). "
         "Atenção também a opções impossíveis, como IG4 e IG5."],
        ["4. Protocolo pelo Trecho da Comunicação",
         "Em perguntas de arquitetura, a banca pergunta o que acontece em um trecho específico: entre suplicante e autenticador é EAP, entre autenticador e servidor é RADIUS; no TLS 1.3, só AEAD. Desenhe o caminho antes de marcar."],
    ],
    "tip": ["Estratégia de Prova",
            "Revise em listas fechadas: 6 funções do NIST CSF 2.0, 4 tiers, 3 IGs, 14 táticas do ATT&CK, 4 grupos do CVSS 4.0, 5 atributos e 4 domínios da 27002, 5 fases da 27035-1, 6 subcláusulas da cláusula 8 da 22301 e 11 princípios da 29100. Os distratores saem dessas mesmas listas."],
})

ref["title"] = "21. Referências e Conferência"
ref["content"] = ("Conferência realizada em 21/09/2026, com aprofundamento em 22/09/2026 (seção 17) e revisão para o padrão Cesgranrio em 02/12/2026 (seções 18 a 20 e ajustes nas anteriores). "
                  "Fontes consultadas ou citadas nesta apostila; os itens indicados como conferir dependem de texto pago (normas ISO/ABNT) ou de versão vigente.")
b = bul(ref, "Normas e guias")
b[1] = b[1] + (" ABNT NBR ISO/IEC 29100:2020; ABNT NBR ISO 22313:2020; ITU-T X.800; RFC 4949; RFC 8446 (TLS 1.3); IEEE 802.1X; NIST Cybersecurity Framework 2.0; CIS Controls v8 e CIS Benchmarks; "
               "MITRE ATT&CK Enterprise; FIRST CVSS v4.0 Specification; FIRST CSIRT Services Framework; CWE Top 25; NIST NVD.")
ref["bullets"].append(
    ["Corrigido na revisão de 02/12/2026",
     "27001 não é a única norma certificável da família; PDCA ausente do texto da 27001 desde 2013; rootkit em modo usuário ou kernel; JWT assinado por HMAC ou chave assimétrica, com payload legível; Diffie-Hellman sem autenticação; "
     "TLS 1.3 só AEAD e ressalvas do sigilo futuro; redação do art. 12 da LGPD; opções de tratamento de risco da ISO 31000:2018."])
S.append(ref)

ap["subtitle"] = ("ISO 27001/27002, Riscos (31000/27005), Continuidade (22301), Incidentes (27035), NIST CSF, CIS, MITRE ATT&CK, CVSS, "
                  "Criptografia, ICP-Brasil, Redes, Malwares, OWASP, Privacidade (LGPD e 29100) e como a Cesgranrio cobra")

json.dump(dados, open(ARQ, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(f"Apostila de Segurança da Informação atualizada: {len(S)} seções.")
