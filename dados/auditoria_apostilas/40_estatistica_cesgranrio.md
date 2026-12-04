# Auditoria 40: Estatística e RLM no padrão Cesgranrio

Data: 03/12/2026. Fase E do `PLANO_MODO_CESGRANRIO.md` (E17). Script: `dados/auditoria_apostilas/aplicar_40_estatistica_cesgranrio.py` (idempotente). Backup: `apostilas_conteudo.backup_20261203_antes_estatistica.json`.

## Base de questões reais e lote B9

Já no banco: BNDES 2024, Conhecimentos Básicos 11 (valor atípico em tabela, E), 15 (coeficiente de variação, B), 16 (tipos de variáveis, C) e Economia 48 (probabilidades proporcionais, E); Matemática Financeira: Ciências Contábeis 44 (A) e Economia 49 (TIR, D), 50 (Price, A), 51 (juros do SAC, A).

Lote B9 importado nesta revisão (`importar_cesgranrio_lote_b9_estatistica.py`), 8 questões:

- BNDES 2024, Ciência de Dados (Prova 8): 39 (Bayes, D), 40 (correlação, C), 41 (quartis e CV, E). Gabarito conferido pelo leitor `analise_gabaritos_cesgranrio`.
- CNU 2024, tarde, gabarito 1, bloco 2 (Prova 10): 43 (histograma, A), 48 (largura do IC, D), 49 (dispersão e subdeclaração de renda, D); bloco 7 (Prova 15): 21 (propriedades de estimador, E), 28 (tipo de amostragem, B). Gabarito conferido em `cnu2024_cadernos_unicos.json`. Na questão 21, a fórmula do estimador foi transcrita em notação linear.

Backup `questions.backup_20261203_antes_lote_b9.json`. Banco: 581 para 589 questões (187 reais da Cesgranrio). Testes `testar_modo_cesgranrio.py`, `testar_simulado.py` (910 respostas verificadas, 0 embaralhadas) e `testar_modo_prova.py` passaram.

Ficou de fora a questão 30 do bloco 7 (expectativa de vida), que depende de um histograma em imagem.

## Correções

1. Seção 8: a t de Student aparecia restrita a "amostra pequena (n < 30)"; vale quando a variância populacional é desconhecida e estimada, com população normal e n - 1 graus de liberdade.
2. Seção 9: mnemônico informal do p-valor substituído pela regra, com o aviso de que não rejeitar H0 não prova H0.
3. Seção 2: menção a FGV e CEBRASPE sem fonte.
4. Travessões em hífen intercalando explicações (seções 2 e 9 e títulos de dicas "Alerta de Prova - ").
5. Exclamações finais em 8 dicas e caixa alta em dicas e na mediana.

O conteúdo matemático já tinha sido conferido em 21 e 22/09/2026; os exemplos foram recalculados de novo (regressão, Price, PG) e estão corretos.

## Acréscimos

- Seção 4: Bayes passo a passo (questão 39) e probabilidades proporcionais (Economia 48).
- Seção 5: quartis contam observações (questão 41).
- Seção 6: CV para comparar variáveis (Básicos 15), dispersão e erro de medida (CNU b2 49), correlação versus regressão (questão 40).
- Seção 14: casos da Cesgranrio em Matemática Financeira (SAC, Price com carência, TIR, saldo devedor).
- Seção 15: tipos de variáveis (Básicos 16), histograma (CNU b2 43) e valor atípico em tabela (Básicos 11).
- Seção 16: escolha da amostragem (CNU b7 28).
- Seção 17: propriedades de estimadores (CNU b7 21) e largura do intervalo de confiança (CNU b2 48).
- Seção nova 21: como a Cesgranrio cobra (16 questões reais).
- Seção 22: referências, refeita a partir da antiga 21, com o histórico das duas revisões.

## Resultado

22 seções (eram 21). Texto de 6.090 para 7.220 palavras; PDF regenerado com 26 páginas (`Concurso SEFAZ/Apostila_Estatistica_RLM.pdf`). Demais apostilas idênticas ao backup; nenhuma palavra desacentuada. Os 16 pontos de exclamação do PDF são fatoriais. "FGV" aparece na referência ao edital SEFAZ-BA 2022 e no glossário; "CEBRASPE", só no glossário de siglas comum a todos os PDFs.

## A conferir

Os mesmos itens da revisão anterior: regras práticas que variam entre autores (n >= 30, n >= 100 e p <= 0,01, número de classes de Sturges) e arredondamentos de valores críticos.
