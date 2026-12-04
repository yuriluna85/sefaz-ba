# Auditoria 30 (02/12/2026): Banco de Dados e BI, padrão Cesgranrio

Fase E do `PLANO_MODO_CESGRANRIO.md`. Script: `dados/auditoria_apostilas/aplicar_30_banco_dados_bi_cesgranrio.py` (idempotente, faz a cópia do JSON antes de gravar). Cópia: `apostilas_conteudo.backup_20261202_antes_banco_dados.json`. PDF regenerado: `Concurso SEFAZ/Apostila_Banco_Dados_BI.pdf` (25 páginas, cerca de 7.600 palavras; antes, 21 seções e cerca de 6.400 palavras; agora, 22 seções, com Referências no fim).

Base da revisão: as 10 questões reais da Cesgranrio ligadas à apostila no banco, todas do BNDES 2024, prova de Desenvolvimento (61, 62, 63, 64, 65, 66, 67, 68, 69 e 70). A questão de CRISP-DM (básicas, 19) fica para a apostila de Ciência de Dados, onde o tema está.

## Erros corrigidos

| Seção | Como estava | Correção | Fonte |
|---|---|---|---|
| 3. Normalização | 5FN "não possa ser decomposta sem perdas ... sem que as dependências de junção sejam consequência das chaves" (frase truncada) | Toda dependência de junção não trivial implicada pelas chaves candidatas; 4FN com determinante superchave | Elmasri e Navathe |
| 7. NoSQL | Colunas largas "otimizadas para compressão e consultas analíticas massivas" | Otimizadas para escrita e leitura por chave de partição; não confundir com banco colunar analítico | Documentação do Cassandra e do HBase; Kleppmann |
| 1. Dica | Título "Alerta de Prova - FGV e CEBRASPE" | Título neutro (sem atribuir a bancas sem evidência) | Regra adotada na auditoria 01 |
| 3. 2FN e 3FN | Só pela chave primária | Definições gerais: todas as chaves candidatas; atributo primo na 3FN | Elmasri e Navathe |

Conferido e mantido: arquitetura ANSI/SPARC, álgebra relacional, ACID, níveis de isolamento e anomalias, 2PL e variações, CAP e PACELC, características do DW de Inmon, 11 áreas do DAMA-DMBOK2, tipos de medida e de SCD, operações OLAP, seis dimensões de qualidade da DAMA UK, data mesh, ARIES.

## Acréscimos

- Seção 2: notação de Chen e grau do relacionamento (q. 63); notação EER e exemplo de especialização total e sobreposta (q. 68); superchave, candidata, primária, alternativa e estrangeira, com o caso do RG (q. 61).
- Seção 4: restrições de integridade no CREATE TABLE, com o CHECK (q. 70).
- Seção 6: SERIALIZABLE não é "uma transação por vez" (q. 69).
- Seção 9: quatro passos de Kimball e como reconhecer a fato (q. 64); medidas não aditivas e taxa calculada no fim (q. 65); tipos de tabela fato.
- Seção 15: metadados do data lake, descoberta automática parcial e data swamp (q. 66).
- Seção 18: monitoramento da qualidade por indicadores (q. 67).
- Seção 21 (nova): "Como a Cesgranrio cobra Banco de Dados e BI", com quatro padrões (conceito em frase curta, caso com esquema de tabelas, absolutos como sinal de erro, raciocínio sobre agregação).
- Seção 22: referências ampliadas e registro da revisão.

## Conferência transversal

Comparadas as 21 apostilas com o backup anterior à Fase E (`apostilas_conteudo.backup_20261201_antes_contabilidade.json`): nenhuma perdeu a seção de Referências.

## A conferir

Se o edital da SEFAZ-BA cobra notação específica de DER (Chen, pés de galinha ou UML); SGBDs citados no edital, para os pontos que variam por produto (UNIQUE com nulos, isolamento, TRUNCATE).
