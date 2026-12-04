# Auditoria 31 (02/12/2026): Ciência de Dados e Big Data, padrão Cesgranrio

Fase E do `PLANO_MODO_CESGRANRIO.md`. Script: `dados/auditoria_apostilas/aplicar_31_ciencia_dados_cesgranrio.py` (idempotente, faz a cópia do JSON antes de gravar e devolve a seção de Referências ao fim). Cópia: `apostilas_conteudo.backup_20261202_antes_ciencia_dados.json`. PDF regenerado: `Concurso SEFAZ/Apostila_Ciencia_Dados_Big_Data.pdf` (26 páginas, cerca de 7.700 palavras; antes, 21 seções e cerca de 6.400 palavras; agora, 23 seções).

Base da revisão: as questões reais da Cesgranrio no banco ligadas ao tema, todas do BNDES 2024: objetivas básicas 19 (CRISP-DM) e Desenvolvimento 54 (lógica fuzzy) e 60 (redes neurais); discursivas de Ciência de Dados 3 (governança de IA), 4 (K-NN) e 5 (JSON para XML). A prova objetiva de Ciência de Dados do BNDES 2024 está na reserva da Fase B e não foi importada; o padrão de cobrança abaixo tem base menor que o das apostilas anteriores.

## Erros corrigidos

| Seção | Como estava | Correção | Fonte |
|---|---|---|---|
| 18. Hadoop | HBase "banco NoSQL colunar" | Banco de colunas largas sobre o HDFS, não colunar analítico | Documentação do Apache HBase |
| 3 e 8. Dicas | "Pegadinha clássica da FGV" (duas vezes) | Títulos neutros, sem atribuição a banca | Regra adotada na auditoria 01 |
| 20. AUC | "Entre 0,5 e 1,0" | Em geral entre 0,5 e 1,0; abaixo de 0,5, pior que o acaso | Fawcett, An introduction to ROC analysis (2006) |
| 16. LGPD | Art. 20 sem a mudança de 2019 | Revisão garantida sem exigência de pessoa natural (Lei 13.853/2019); auditoria da ANPD quando houver recusa por segredo comercial (§ 2º) | Lei 13.709/2018, art. 20 |

Conferido e mantido: fases do CRISP-DM, KDD e SEMMA, escalonamento e codificação, Ridge e Lasso, ensembles, K-Means, DBSCAN, Apriori e lift, métricas de classificação, HDFS e YARN, Spark e execução tardia, PLN, MLOps e deriva, NIST AI RMF e ISO/IEC 42001.

## Acréscimos

- Seção 1: tarefas de cada fase do CRISP-DM 1.0, com a tradução "Desenvolvimento" usada pela Cesgranrio para deployment (q. 19 das básicas).
- Seção 3: passos do K-NN e a discursiva 4 resolvida (as duas classes dão positivo; distâncias conferidas por código).
- Seção 12: gradiente que desaparece, ReLU e Leaky ReLU (q. 60) e os distratores da questão.
- Seção 16: justiça e equidade, estudo Gender Shades (discursiva 3) e medidas de mitigação.
- Seção 21 (nova): lógica fuzzy e sistemas de inferência (q. 54).
- Seção 22 (nova): "Como a Cesgranrio cobra Ciência de Dados e IA", com cinco padrões (fase certa do processo, uma afirmação moderada entre absolutas, discursiva com cálculo, discursiva conceitual com caso real, formatos de dados).
- Seção 23: referências ampliadas e registro da revisão.

## A conferir

Importar a prova objetiva de Ciência de Dados do BNDES 2024 (reserva da Fase B) e revisar a seção 22 com essa base; situação do PL 2.338/2023 (IA); se o edital da SEFAZ-BA cobra IA generativa e agentes.
