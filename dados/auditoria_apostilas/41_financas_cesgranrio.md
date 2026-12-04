# Auditoria 41: Finanças Públicas e Orçamento no padrão Cesgranrio

Data: 03/12/2026. Fase E do `PLANO_MODO_CESGRANRIO.md` (E18). Script: `dados/auditoria_apostilas/aplicar_41_financas_cesgranrio.py` (idempotente). Backup: `apostilas_conteudo.backup_20261203_antes_financas.json`.

## Base de questões reais e lote B10

Já no banco: CNU 2024, tarde, bloco 2, 2 (transparência, A), bloco 6, 33 (metas fiscais, E), bloco 7, 35 (receita corrente e de capital, B); BNDES 2024, Conhecimentos Básicos 6 (política fiscal, E) e 8 (subsídios, C), Economia 43 (NFSP, D) e 44 (sistema tributário, D), Ciências Contábeis 68 (relato integrado, D) e 70 (encontro de contas, D).

Lote B10 importado nesta revisão (`importar_cesgranrio_lote_b10_financas.py`), 12 questões do CNU 2024, gabarito 1:

- Manhã, Conhecimentos Gerais (iguais nos blocos 1 a 7): 4 (conteúdo da LDO, E), 5 (pessoal e RCL, C), 19 (estimar receita e fixar despesa, D), 20 (limitação de empenho, C).
- Tarde, bloco 6: 31 (orçamento-programa, B). Bloco 7: 31 (despesas de capital, D), 33 (dívida fundada no passivo financeiro, E), 34 (LRF, art. 44, E), 36 (orçamento impositivo, B), 37 (função alocativa, C), 38 (orçamento de investimento, D), 39 (descentralização de créditos, A).

Gabaritos conferidos em `cnu2024_cadernos_unicos.json`. Backup `questions.backup_20261203_antes_lote_b10.json`. Banco: 589 para 601 questões (199 reais da Cesgranrio). Testes `testar_modo_cesgranrio.py`, `testar_simulado.py` (958 respostas verificadas, 0 embaralhadas) e `testar_modo_prova.py` passaram. As questões 31 e 33 do bloco 7 ficaram com assunto Contabilidade Pública.

## Correções

1. Seção 2: a LDO aparecia com "política de pessoal" no art. 165, § 2º. A redação após a EC 109/2021 fala em diretrizes de política fiscal e metas; aumento de pessoal depende de autorização na LDO pelo art. 169, § 1º, II.
2. Seção 5: lançamento "privativo de receitas tributárias"; pelo art. 52 da Lei 4.320/1964, alcança impostos diretos e outras rendas com vencimento determinado em lei, regulamento ou contrato.
3. Seção 7: cancelamento de restos a pagar como receita orçamentária; o MCASP trata como baixa de passivo, e o art. 38 da Lei 4.320/1964 cuida da anulação de despesa.
4. Seção 9: dica do art. 42 exigia caixa para "100% dos Restos a Pagar"; a regra alcança as obrigações assumidas nos últimos 8 meses.
5. Seção 10: fila de precatórios para "micro e pequenas empresas" (sem base; o art. 100, § 20, trata do parcelamento de precatório de valor alto) e "regime especial" atribuído à EC 113/2021 (é dos arts. 101 a 105 do ADCT). Seção reescrita com a EC 136/2025.
6. Seção 12: Fundo de Compensação atribuído à LC 214/2025 (instituído pela EC 132/2023); habilitação conferida (LC 214/2025, art. 388; Portaria RFB nº 635/2025).
7. Seção 8: falta da ressalva da revisão geral anual no limite prudencial; compensação da renúncia de receita imprecisa.
8. Seção 14: título que atribuía as armadilhas à FGV e ao CEBRASPE.
9. Travessões em hífen dentro de parênteses; exclamações e caixa alta em todas as dicas.

## Acréscimos

- Conteúdo da LDO na LRF (art. 4º); demais fontes de créditos adicionais; despesas de capital na Lei 4.320/1964 com o exemplo da questão 31; limites de pessoal da União e dos Municípios; leitura de percentuais de pessoal (questão 5); LRF, arts. 44, 48 e 51; dívida fundada no passivo financeiro; ARO a partir do 10º dia do exercício.
- Seção nova 15: orçamento tradicional e orçamento-programa, orçamento impositivo, limitação de empenho, descentralização de créditos, metas fiscais e NFSP, política fiscal e subsídios.
- Seção nova 16: como a Cesgranrio cobra (21 questões reais).
- Seção nova 17: referências, que a apostila não tinha.

## Resultado

17 seções (eram 14). Texto de 3.310 para 5.070 palavras; PDF regenerado com 20 páginas (`Concurso SEFAZ/Apostila_Finanças_Publicas.pdf`). Demais apostilas idênticas ao backup; nenhuma palavra desacentuada nem ponto de exclamação. "FGV" aparece só no glossário comum; "micro e pequenas", só na nota de correção. A caixa alta para ênfase dentro dos tópicos foi mantida, como nas demais apostilas; só as dicas foram limpas.

## A conferir

- Percentuais e faixas da EC 136/2025 para estados e municípios.
- Dispositivo exato da norma de descentralização de créditos reproduzida na questão 39 do bloco 7.
- Encargos originais da Lei nº 9.496/1997 (de 6% a 9% ao ano).
- Tratamento do cancelamento de restos a pagar na edição vigente do MCASP.
- Alterações da Portaria RFB nº 635/2025 em 2026 (Portaria RFB nº 727/2026, citada por um escritório).

## Fontes consultadas em 03/12/2026

- https://planalto.gov.br/ccivil_03/constituicao/Emendas/Emc/emc114.htm
- https://planalto.gov.br/ccivil_03/constituicao/Emendas/Emc/emc136.htm
- https://www.camara.leg.br/noticias/1198404-congresso-nacional-promulga
- https://tce.sp.gov.br/publicacoes/impactos-novo-regime-precatorios-ec-1362025-sobre-gestao-fiscal-e-financeira-municipios
- https://www.normaslegais.com.br/legislacao/portaria-rfb-635-2025.htm
- https://www.machadomeyer.com.br/pt/inteligencia-juridica/publicacoes-ij/tributario-ij/rfb-publica-portaria-sobre-a-habilitacao-dos-titulares-de-beneficios-de-icms
- https://demarest.com.br/wp-content/uploads/2025/11/Client-Alert-REFORMA_TRIBUTARIA_-_BENEFICIOS_FISCAIS_OU_FINANCEIROS_FISCAIS.pdf
