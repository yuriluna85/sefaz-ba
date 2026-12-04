# Auditoria 36: Middleware, Mensageria e Observabilidade no padrão Cesgranrio

Data: 03/12/2026. Fase E do `PLANO_MODO_CESGRANRIO.md` (E13). Script: `dados/auditoria_apostilas/aplicar_36_middleware_cesgranrio.py` (idempotente). Backup: `apostilas_conteudo.backup_20261203_antes_middleware.json`.

## Base de questões reais

Nenhuma questão real da Cesgranrio sobre mensageria, servidores de aplicação ou observabilidade no banco nem nos cadernos oficiais já baixados (BNDES 2024: Desenvolvimento, Cibersegurança e Ciência de Dados; CNU 2024, bloco 2, tarde). As mais próximas tratam de intermediários e de arquitetura distribuída: BNDES 2024, Desenvolvimento, 41 (conteinerização e orquestração de microsserviços) e 47 (proxy reverso); BNDES 2024, Cibersegurança, 54 (firewall proxy). A seção "Como a Cesgranrio cobra" cita essas três e traz o aviso de base pequena, conforme o critério de aceite do plano. Nenhum lote novo.

## Correções

1. Seção 2: o JBoss AS foi renomeado para WildFly em 2013; a primeira versão com o novo nome (WildFly 8) saiu em 2014.
2. Seção 3: "dois fases" corrigido para "confirmação em duas fases".
3. Seção 6: o ZooKeeper deixou de ser suportado no Kafka 4.0 (2025); KRaft passou a ser o único modo.
4. Seção 7: desde o Kafka 3.0, o padrão do produtor é acks=all com idempotência ativada.
5. Seção 12: afirmação sem fonte de que as portas do Zabbix são "cobradas com frequência" substituída pela regra das portas.
6. Seção 13: situação do OpenSearch (OpenSearch Software Foundation, ligada à Linux Foundation, desde setembro de 2024) e licença AGPL oferecida pelo Elastic desde agosto de 2024.
7. Seção 14: gRPC não significa "Google Remote Procedure Call" (acrônimo recursivo; projeto na CNCF).
8. Seção 14: Circuit Breaker, Retry e Bulkhead não pertencem ao catálogo EIP de Hohpe e Woolf; foram popularizados por Michael Nygard (Release It!).
9. Seção 14: dica sem ponto de exclamação e sem caixa alta.
10. Referências: a apostila remetia a uma "apostila de Desenvolvimento e Arquiteturas" que não existe; padrões de microsserviços e REST x SOAP estão na apostila de Engenharia de Software.

## Acréscimos

- Seção nova 15: RabbitMQ (exchanges direct, fanout, topic e headers; portas 5672, 5671 e 15672; filas quorum e streams; filas espelhadas clássicas retiradas no 4.0), MQTT (QoS 0, 1 e 2; curingas; mensagem retida; Last Will), proxy reverso (questão 47) e proxy de encaminhamento (questão 54 de Cibersegurança), API gateway e BFF.
- Seção nova 16: como a Cesgranrio cobra, com aviso de base pequena.
- Referências passam a 17.

## Resultado

17 seções (eram 15). Texto de 3.970 para 4.960 palavras; PDF regenerado com 20 páginas (`Concurso SEFAZ/Apostila_Middleware_Mensageria_Observabilidade.pdf`). Demais apostilas idênticas ao backup; nenhuma palavra desacentuada. Os dois pontos de exclamação no PDF pertencem ao título do livro Release It!.

## A conferir

- Portas e padrões na versão instalada de cada produto (Kafka, RabbitMQ, Zabbix, WildFly).
- Questões reais de mensageria e observabilidade da Cesgranrio em cadernos oficiais ainda não consultados (ou na prova da SEFAZ-BA, na Fase F).

## Fontes

Documentação oficial dos produtos citada nas referências da apostila (Apache Kafka 3.0 e 4.0, RabbitMQ 4.0, OpenSearch Software Foundation, Elastic, gRPC). Nesta revisão não houve nova consulta à web; as datas vieram do conhecimento já registrado e estão marcadas para conferência na versão em uso.
