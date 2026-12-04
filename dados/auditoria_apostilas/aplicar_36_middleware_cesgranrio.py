"""Fase E do PLANO_MODO_CESGRANRIO.md: apostila de Middleware, Mensageria e Observabilidade.

1. Correções da releitura de 03/12/2026: ano da renomeação do JBoss AS para WildFly; "dois fases" (duas fases);
   ZooKeeper retirado no Kafka 4.0 (2025); padrão do produtor desde o Kafka 3.0 (acks=all e idempotência);
   situação do OpenSearch (fundação desde 2024) e licença AGPL do Elasticsearch (2024); sigla do gRPC;
   Circuit Breaker, Retry e Bulkhead atribuídos ao catálogo EIP de Hohpe e Woolf (são de Nygard); afirmação sem
   fonte de que as portas do Zabbix são "cobradas com frequência"; referência a uma apostila inexistente
   ("Desenvolvimento e Arquiteturas"); ponto de exclamação e caixa alta em dica.
2. Acréscimos: RabbitMQ (AMQP 0-9-1, exchanges, filas quorum), MQTT (QoS, retenção, testamento) e proxies
   reversos e API gateways (BNDES 2024, Desenvolvimento, 47; Cibersegurança, 54). Seções novas 15 (RabbitMQ, MQTT
   e proxies) e 16 ("Como a Cesgranrio cobra", com aviso: nenhuma questão real sobre mensageria, servidores de
   aplicação ou observabilidade; as mais próximas são 41, 47 e 54); referências passam a 17.
Idempotente. Relatório: dados/auditoria_apostilas/36_middleware_cesgranrio.md
Uso (na pasta do app): python dados/auditoria_apostilas/aplicar_36_middleware_cesgranrio.py
"""
import json
import os
import shutil
import sys

APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARQ = os.path.join(APP, "apostilas_conteudo.json")
BACKUP = os.path.join(APP, "apostilas_conteudo.backup_20261203_antes_middleware.json")
with open(ARQ, encoding="utf-8") as f:
    dados = json.load(f)
ap = next(a for a in dados if a["title"] == "Manual: Middleware, Mensageria e Observabilidade")
S = ap["sections"]

if any(s["title"].startswith("16. Como a Cesgranrio") for s in S):
    print("Apostila de Middleware já atualizada para a Cesgranrio; nada a fazer.")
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


# ------------------------------------------------------------ 2. WildFly
s2 = sec("2. Servidores de Aplicação")
b = bul(s2, "WildFly e JBoss EAP")
b[1] = trocar(b[1], "(o antigo JBoss AS, renomeado em 2014)",
              "(o antigo JBoss AS, renomeado em 2013; a primeira versão com o novo nome, o WildFly 8, saiu em 2014)")

# ------------------------------------------------------------ 3. XA
s3 = sec("3. Fundamentos de Mensageria")
b = bul(s3, "Transações distribuídas")
b[1] = trocar(b[1], "(dois fases, two-phase commit)", "(confirmação em duas fases, two-phase commit)")

# ------------------------------------------------------------ 6 e 7. Kafka
s6 = sec("6. Apache Kafka: Arquitetura")
b = bul(s6, "Metadados: ZooKeeper e KRaft")
b[1] = trocar(b[1], "nas versões mais recentes o ZooKeeper deixou de ser suportado. Conferir a versão em uso.",
              "a partir do Kafka 4.0 (2025), o ZooKeeper deixou de ser suportado e o KRaft passou a ser o único modo. Versões 3.x ainda "
              "aceitam os dois; confira a versão em uso.")
s7 = sec("7. Apache Kafka: Garantias")
b = bul(s7, "Confirmação do produtor")
b[1] = b[1] + " Desde o Kafka 3.0, o padrão do produtor é acks=all com enable.idempotence=true, o que evita duplicidade causada por reenvio do produtor."

# ------------------------------------------------------------ 12. Zabbix
s12 = sec("12. Prometheus, Grafana e Zabbix")
s12["tip"][1] = trocar(s12["tip"][1], "A diferença entre as portas 10050 (agente) e 10051 (servidor) é cobrada com frequência.",
                       "Guarde as portas: 10050 no agente (verificações passivas) e 10051 no servidor ou proxy (verificações ativas, enviadas pelo agente).")

# ------------------------------------------------------------ 13. OpenSearch
s13 = sec("13. Elastic Stack")
b = bul(s13, "OpenSearch")
b[1] = trocar(b[1], "É um fork do Elasticsearch e do Kibana mantido pela comunidade e pela AWS, resultado da mudança de licença do Elastic.",
              "É um fork do Elasticsearch e do Kibana criado pela AWS em 2021, depois que o Elastic trocou a licença Apache 2.0 por licenças "
              "restritivas. Desde setembro de 2024 é mantido pela OpenSearch Software Foundation, ligada à Linux Foundation. Em agosto de 2024, "
              "o Elastic voltou a oferecer o Elasticsearch também sob a licença aberta AGPL.")

# ------------------------------------------------------------ 14. gRPC, resiliência, dica
s14 = sec("14. Aprofundamento")
b = bul(s14, "gRPC (Google Remote Procedure Call)")
b[0] = "gRPC"
b[1] = b[1] + (" O nome é um acrônimo recursivo (gRPC Remote Procedure Calls), e não 'Google RPC'; o projeto nasceu no Google e hoje é "
               "mantido na CNCF.")
b = bul(s14, "Padrões de Resiliência na Integração")
b[0] = "Padrões de Resiliência na Integração"
b[1] = b[1] + (" Esses três padrões não fazem parte do catálogo Enterprise Integration Patterns, de Hohpe e Woolf; foram popularizados por "
               "Michael Nygard, no livro Release It!, e por bibliotecas como Resilience4j. Timeout e fallback (resposta alternativa) completam o conjunto.")
s14["tip"] = ["Event Sourcing Dá Auditoria Nativa",
              "No modelo tradicional, guarda-se só o estado atual. No Event Sourcing, guardam-se todos os eventos, e o estado de qualquer momento "
              "passado pode ser reconstruído, o que atende a sistemas que precisam de trilha de auditoria fiscal completa."]

# ------------------------------------------------------------ novas seções antes das referências
ref = S.pop()
assert ref["title"].startswith("15. Referências")

S.append({
    "title": "15. RabbitMQ, MQTT e Proxies Reversos",
    "content": "Três peças de middleware que a apostila ainda não detalhava: o broker RabbitMQ, o protocolo MQTT, usado em IoT, e os "
               "intermediários HTTP (proxy reverso e API gateway), que aparecem em questões reais da Cesgranrio.",
    "bullets": [
        ["RabbitMQ e o Modelo AMQP 0-9-1",
         "O produtor publica em uma exchange, e não direto na fila. A exchange roteia para filas ligadas a ela por bindings: direct (chave de "
         "roteamento exata), fanout (todas as filas ligadas, como difusão), topic (padrões com * para uma palavra e # para zero ou mais) e "
         "headers (atributos do cabeçalho). A exchange padrão, sem nome, entrega na fila cujo nome é igual à chave. Portas: 5672 (AMQP), 5671 "
         "(AMQP com TLS) e 15672 (interface de gerenciamento). Confirmações do consumidor (ack, nack) e do publicador (publisher confirms) "
         "garantem a entrega."],
        ["RabbitMQ: Filas Quorum e Streams",
         "As filas quorum replicam as mensagens entre nós pelo algoritmo Raft e são a opção recomendada para alta disponibilidade; as antigas "
         "filas clássicas espelhadas foram retiradas no RabbitMQ 4.0. Os streams guardam um log que pode ser relido, em modelo parecido com o do Kafka."],
        ["MQTT",
         "Protocolo de publicação e assinatura leve, sobre TCP, para dispositivos com pouca banda e energia (IoT). Portas 1883 e 8883 (com TLS). "
         "Níveis de QoS: 0 (no máximo uma vez), 1 (pelo menos uma vez) e 2 (exatamente uma vez, com quatro mensagens de confirmação). Tópicos "
         "hierárquicos com curingas + (um nível) e # (vários níveis); mensagem retida (retained) entregue a quem assina depois; testamento (Last "
         "Will) publicado pelo broker se o cliente cair sem avisar."],
        ["Proxy Reverso",
         "Intermediário que fica na frente dos servidores, recebe todas as requisições dos clientes, verifica e encaminha as válidas aos servidores "
         "internos (BNDES 2024, Desenvolvimento, questão 47). Funções: esconder os servidores, terminar TLS, balancear carga, fazer cache e "
         "compressão e servir de ponto para regras de WAF e limitação de taxa. Exemplos: Nginx, HAProxy, Envoy, Traefik e Apache httpd com "
         "mod_proxy. O proxy de encaminhamento (forward) fica do lado dos clientes internos e intermedeia, no nível de aplicação, o acesso "
         "deles a sítios externos, aplicando a política de restrição; na questão 54 de Cibersegurança, a banca o chamou de 'firewall proxy'."],
        ["API Gateway",
         "Proxy reverso especializado em APIs: ponto único de entrada para os microsserviços, com autenticação e autorização (por exemplo, "
         "validação de tokens OAuth 2.0 e JWT), limitação de taxa, roteamento por caminho e versão, transformação de requisições, cache e métricas. "
         "Exemplos: Kong, Apigee, AWS API Gateway e Azure API Management. O padrão BFF cria um gateway por tipo de cliente (web, celular)."],
    ],
    "tip": ["Exchange Roteia, Fila Guarda",
            "No RabbitMQ, o produtor nunca escreve direto na fila: a exchange decide para quais filas a mensagem vai. Fanout difunde, direct "
            "compara a chave exata, topic compara padrões."],
})

S.append({
    "title": "16. Como a Cesgranrio Cobra Middleware e Integração",
    "content": "Aviso: o banco do simulado não tem questão real da Cesgranrio sobre mensageria, servidores de aplicação ou observabilidade, e os "
               "cadernos oficiais abertos já consultados (BNDES 2024 e CNU 2024) não trazem outras. As mais próximas tratam de intermediários e "
               "de arquitetura distribuída: BNDES 2024, Desenvolvimento, 41 (conteinerização e orquestração de microsserviços) e 47 (proxy "
               "reverso); BNDES 2024, Cibersegurança, 54 (proxy de aplicação). Os padrões abaixo vêm dessas três, com essa ressalva.",
    "bullets": [
        ["1. Descrição Funcional, Nome Implícito",
         "Na questão 47, as cinco alternativas descrevem componentes sem nomeá-los: IDS (monitora e alerta), canal cifrado (TLS), VPN, firewall "
         "e, a correta, o intermediário que recebe, verifica e encaminha as requisições. É preciso reconhecer o componente pela função."],
        ["2. Intermediários Vizinhos",
         "Proxy reverso (do lado dos servidores), proxy de encaminhamento (do lado dos clientes), API gateway (proxy reverso de APIs), balanceador "
         "de carga, firewall e IDS são vizinhos de conceito. Monte um quadro com quem fica na frente de quem e o que cada um faz com a requisição."],
        ["3. Papéis em Arquiteturas Distribuídas",
         "Na questão 41, a banca testou a divisão de papéis entre ferramentas (empacotar x orquestrar). Em mensageria, a divisão equivalente é "
         "produtor, broker e consumidor; exchange e fila no RabbitMQ; tópico, partição e grupo de consumidores no Kafka."],
        ["4. O Que Treinar Mesmo Sem Questão Real",
         "Fila x tópico; semânticas de entrega e idempotência; partições e ordem no Kafka; liveness x readiness; os três pilares da "
         "observabilidade e os sinais dourados; pull do Prometheus; portas padrão mais conhecidas."],
    ],
    "tip": ["Estratégia de Prova",
            "Em questão de intermediário, pergunte onde ele fica (do lado de quem) e o que faz com a requisição (encaminha, bloqueia, alerta, "
            "cifra). Em questão de mensageria, pergunte quem recebe cada mensagem (um consumidor ou todos os assinantes)."],
})

ref["title"] = "17. Referências e Conferência"
ref["content"] = ("Conferência realizada em 21/09/2026, com aprofundamento em 22/09/2026 (seção 14) e revisão para o padrão Cesgranrio em "
                  "03/12/2026 (seções 15 e 16 e ajustes nas anteriores). Apostila criada a partir do programa SEFAZ-CE 2026 (FCC), área B02.")
b = bul(ref, "Referências")
b[1] = b[1] + (" Revisão de 03/12/2026: documentação do RabbitMQ (AMQP 0-9-1, filas quorum, notas do 4.0); especificação MQTT 3.1.1 e 5.0 "
               "(OASIS); notas de versão do Apache Kafka 3.0 e 4.0; OpenSearch Software Foundation; anúncio da licença AGPL do Elastic (2024); "
               "gRPC (CNCF); Nygard, Release It!; cadernos e gabaritos oficiais do BNDES 2024 (Desenvolvimento e Cibersegurança).")
b = bul(ref, "Lacunas conhecidas")
b[1] = trocar(b[1], "Padrões de microsserviços (BFF, CQRS, Saga, Circuit Breaker) serão tratados na apostila de Desenvolvimento e Arquiteturas.",
              "Padrões de microsserviços (BFF, CQRS, Saga, API Gateway) e a comparação entre REST e SOAP estão na apostila de Engenharia de Software.")
ref["bullets"].append(
    ["Corrigido na revisão de 03/12/2026",
     "Ano da renomeação para WildFly; 'duas fases' no XA; ZooKeeper retirado no Kafka 4.0; padrão acks=all e idempotência desde o Kafka 3.0; "
     "situação do OpenSearch e licença AGPL do Elasticsearch; sigla do gRPC; padrões de resiliência atribuídos a Nygard, e não ao catálogo EIP; "
     "afirmação sem fonte sobre as portas do Zabbix; referência a apostila inexistente; exclamação e caixa alta em dica."])
S.append(ref)

ap["subtitle"] = ap["subtitle"] + ", RabbitMQ, MQTT, Proxies e API Gateways e como a Cesgranrio cobra"

with open(ARQ, "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False, indent=2)
print(f"Apostila de Middleware atualizada: {len(S)} seções.")
