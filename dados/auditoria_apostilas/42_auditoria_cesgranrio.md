# Auditoria 42: Auditoria Fiscal e Contábil no padrão Cesgranrio

Data: 03/12/2026. Fase E do `PLANO_MODO_CESGRANRIO.md` (E19). Script: `dados/auditoria_apostilas/aplicar_42_auditoria_cesgranrio.py` (idempotente; reaplicado uma vez a partir do backup para ajustar dicas e hífens). Backup: `apostilas_conteudo.backup_20261203_antes_auditoria.json`.

## Base de questões reais e lote B11

Já no banco: BNDES 2024, Ciências Contábeis 65 (NBC TA 300, D), 66 (NBC TA 700, C), 67 (NBC TA 701, A) e 68 (relato integrado, D).

Lote B11 importado nesta revisão (`importar_cesgranrio_lote_b11_auditoria.py`), 4 questões:

- CNU 2024, tarde, gabarito 1: bloco 2, 1 (tratamento de riscos acima da tolerância, C); bloco 6, 16 (teste de hipótese de proporção em auditoria interna, B); bloco 7, 11 (gestão de riscos e governança pública, C). Na questão 1 do bloco 2, o mapa de calor foi descrito em texto.
- BNDES 2024, Ciências Contábeis, 53 (ECF substituiu a DIPJ, D).

Backup `questions.backup_20261203_antes_lote_b11.json`. Banco: 601 para 605 questões (203 reais da Cesgranrio). Testes `testar_modo_cesgranrio.py`, `testar_simulado.py` (974 respostas verificadas, 0 embaralhadas) e `testar_modo_prova.py` passaram.

A questão 64 do BNDES (indicativos de risco na NBC TA 315 R2) ficou de fora: o caderno corta parte das alternativas, e a justificativa de cada uma exigiria o texto do apêndice da norma.

Base pequena: 8 questões, nenhuma de prova de auditor fiscal. Não há questão da Cesgranrio no banco sobre fiscalização tributária (CTN, levantamento de estoques).

## Correções

A apostila tinha sido conferida em 21 e 22/09/2026, e a releitura não encontrou erro de conteúdo nas normas de auditoria. Ajustes de forma:

1. Hífens usados como travessão (seções 4, 5, 6, 8 e 9).
2. Exclamações e caixa alta nas dicas; dicas 1, 8 e 18 reescritas.

A caixa alta para ênfase dentro dos tópicos foi mantida, como nas demais apostilas.

## Acréscimos

- Seção 2: auditoria inicial e auditor antecessor (NBC TA 300; BNDES 65).
- Seção 6: teste de hipótese em auditoria interna (CNU b6 16).
- Seção 8: responsabilidades da administração, da governança e do auditor (NBC TA 700; BNDES 66) e finalidade dos PAAs (BNDES 67).
- Seção 9: ECF no SPED (IN RFB 1.422/2013; BNDES 53).
- Seção nova 19: processo de gestão de riscos (ISO 31000, COSO ERM), apetite e tolerância (CNU b2 1), riscos e governança pública (Decreto 9.203/2017, IN Conjunta MP/CGU 1/2016; CNU b7 11), modelo de três linhas (IIA, 2020), auditoria interna governamental (IN SFC/CGU 3/2017), relato integrado (BNDES 68).
- Seção nova 20: como a Cesgranrio cobra (8 questões reais).
- Seção 21: referências, refeita a partir da antiga 19, com o histórico das revisões.

## Resultado

21 seções (eram 19). Texto de 5.490 para 6.420 palavras; PDF regenerado com 24 páginas (`Concurso SEFAZ/Apostila_Auditoria_Fiscal.pdf`). Demais apostilas idênticas ao backup; nenhuma palavra desacentuada nem ponto de exclamação. O filtro "Auditoria" do gerador também regravou `Apostila_Auditoria_Fiscal_TI.pdf` (apostila de Carreira), cujo conteúdo não mudou.

## A conferir

Os itens anteriores (Lei nº 7.014/1996, art. 4º, § 4º; norma estadual de auditoria de estoques; revisões das NBC TA; prazos de guarda; alcance do edital da SEFAZ-BA em auditoria contábil) e a vigência da NBC TI 01.
