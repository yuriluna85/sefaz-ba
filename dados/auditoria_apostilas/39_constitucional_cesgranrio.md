# Auditoria 39: Direito Constitucional no padrão Cesgranrio

Data: 03/12/2026. Fase E do `PLANO_MODO_CESGRANRIO.md` (E16). Script: `dados/auditoria_apostilas/aplicar_39_constitucional_cesgranrio.py` (idempotente). Backup: `apostilas_conteudo.backup_20261203_antes_constitucional.json`.

## Base de questões reais e lote B8

Já no banco: 5 questões do BNDES 2024, Direito: 43 (emissão de moeda, B), 49 (terceirização, D), 51 (operações externas, Senado, A), 52 (LDO e agências de fomento, E), 61 (iniciativa parlamentar e despesa, C).

Lote B8 importado nesta revisão (`importar_cesgranrio_lote_b8_constitucional.py`): 4 questões da prova da manhã do CNU 2024 (Conhecimentos Gerais, gabarito 1, iguais nos blocos 1 a 7): 1 (igualdade na jurisprudência do STF, E), 2 (separação de poderes, A), 3 (presidencialismo de coalizão, E), 12 (Câmara dos Deputados, D). Gabarito conferido automaticamente em `cnu2024_cadernos_unicos.json`. Backup `questions.backup_20261203_antes_lote_b8.json`. Banco: 577 para 581 questões (179 reais da Cesgranrio). Testes `testar_modo_cesgranrio.py`, `testar_simulado.py` e `testar_modo_prova.py` passaram.

Decisões do STF citadas nas justificativas e conferidas na web em 03/12/2026: ADPF 334 (prisão especial por diploma, não recepcionada, 31/03/2023), ADPF 336 (trabalho do preso abaixo do salário mínimo, válido, 2021) e Tema 698 (intervenção judicial em políticas públicas).

## Correções

1. Seção 8 e pegadinha 3: imunidade recíproca restrita a estatais "em regime de monopólio"; o STF a reconhece à ECT também em atividades concorrenciais e a nega à mista com ações em bolsa voltada ao lucro (Tema 508).
2. Seção 8: Súmula Vinculante 57 com "suportes magnéticos" (a súmula fala em suportes usados exclusivamente para fixar o livro eletrônico).
3. Seção 8: imunidade musical incompleta (faltavam obras interpretadas por artistas brasileiros, suportes e a ressalva da replicação industrial).
4. Seção 8: imunidade religiosa sem a redação da EC 132/2023.
5. Seção 9 e dica: os 35% do ICMS aos municípios seguem lei estadual, com no mínimo 10 pontos por indicadores educacionais (não "até 35% por indicadores"); regra anterior era três quartos e um quarto.
6. Seção 10: o Imposto Seletivo integra a base do IBS e da CBS (art. 153, § 6º, IV); a apostila dizia o contrário.
7. Seção 10: a alíquota de referência do IBS não é teto; vale para o ente que não fixar a sua.
8. Seção 11: instâncias do contencioso do IBS descritas de forma confusa; refeitas conforme a LC nº 227/2026 (câmaras de julgamento, câmaras recursais paritárias, Câmara Superior; Câmara Nacional de Integração com 4 + 4 + 4 membros).
9. Seção 6: lista incompleta de matérias vedadas a medida provisória; ADC descrita como ação "contra" lei; Governador do DF fora dos legitimados.
10. Seção 7: exceções de anterioridade da CIDE e do ICMS sobre combustíveis valem para o restabelecimento de alíquotas.
11. Pegadinha 6 chamada de "Cláusula de Barreira" (termo do direito eleitoral).
12. Mnemônico chulo na dica da seção 4; "crucial" e "no que tange"; título que atribuía as armadilhas à FGV e ao CEBRASPE; "alta probabilidade de cobrança" sem fonte; exclamações e caixa alta em dicas.

## Acréscimos

- Tema 225 nos estados e municípios: exigência de regulamentação local (seção 2).
- Igualdade na jurisprudência do STF, com as cinco decisões da questão 1 do CNU (seção 2).
- Terceirização, livre iniciativa e Tema 725 (seção 1); emissão de moeda pelo BCB (seção 4).
- Seção nova 13: separação de poderes e controle judicial, sistema de governo, Câmara e Senado, competências privativas do Senado, iniciativa de leis e criação de despesa (Tema 917), leis orçamentárias.
- Seção nova 14: como a Cesgranrio cobra (9 questões reais).
- Seção nova 15: referências, que a apostila não tinha.

## Resultado

15 seções (eram 12). Texto de 3.540 para 5.060 palavras; PDF regenerado com 18 páginas (`Concurso SEFAZ/Apostila_Direito_Constitucional.pdf`). Demais apostilas idênticas ao backup; nenhuma palavra desacentuada nem ponto de exclamação. "FGV" aparece só no glossário de siglas comum a todos os PDFs; "crucial" e "no que tange", só na nota de correção.

## A conferir

- Texto oficial da LC nº 227/2026 (arts. 88 a 96): a composição das câmaras veio de resumos secundários.
- Tratamento do ICMS e do ISS na base do IBS e da CBS durante a transição (LC nº 214/2025).
- Jurisprudência do STF sobre imunidade recíproca de estatais.

## Fontes consultadas em 03/12/2026

- https://noticias.stf.jus.br/?p=57809
- https://legis.senado.leg.br/norma/36953299
- https://legis.senado.leg.br/norma/33990437
- https://www.dizerodireito.com.br/2021/03/o-preso-que-trabalhar-pode-receber-um.html
- https://www.conjur.com.br/?p=324992
- https://planalto.gov.br/ccivil_03/leis/lcp/Lcp227.htm
- https://apet.org.br/?p=136879
