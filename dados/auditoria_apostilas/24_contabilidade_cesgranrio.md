# Auditoria 24 (01/12/2026): Contabilidade Geral e de Custos, padrão Cesgranrio

Fase E do `PLANO_MODO_CESGRANRIO.md`. Script: `dados/auditoria_apostilas/aplicar_24_contabilidade_cesgranrio.py` (idempotente). Cópia do JSON antes da mudança: `apostilas_conteudo.backup_20261201_antes_contabilidade.json`. PDF regenerado: `Concurso SEFAZ/Apostila_Contabilidade_Geral.pdf` (19 páginas, cerca de 6.500 palavras; antes, 12 seções).

## Erros corrigidos (7)

| Seção | Como estava | Correção | Fonte |
|---|---|---|---|
| 10. Setor Público | PCASP com contas orçamentárias nas classes 6 e 7 e patrimoniais nas classes 1 a 5 | Patrimoniais 1 a 4 (Ativo, Passivo e PL, VPD, VPA); orçamentárias 5 e 6; controle 7 e 8 | PCASP (STN) |
| 3. DRE | Resultado antes do resultado financeiro chamado de "EBITDA / LAJIDA" | É o EBIT (Lajir); o EBITDA soma de volta depreciação, amortização e exaustão | Conceito de EBITDA; BNDES 2024, Contábeis, q. 36 |
| 6. Provisões (dica) | Faixas "possível 10% a 50%" e "remota menos de 10%" | Sem percentuais; provável = mais provável que sim do que não | CPC 25, item 23 |
| 12. Síntese | Mnemônico "DEPA" | DEPPA (já corrigido no texto da seção 3 em 22/09) | Lei 6.404/1976, art. 190 |
| 2 e 12. Reserva legal | Limite de 20% do "capital social realizado" | 20% do capital social | Lei 6.404/1976, art. 193 |
| 5. Impairment | Teste "obrigatório" para todo imobilizado e intangível | Aplica-se havendo indício; anual para goodwill, intangível de vida indefinida e intangível ainda não disponível para uso | CPC 01, itens 9 e 10 |
| 7. DFC e DVA | Ambas "obrigatórias pela Lei 6.404" | DFC dispensada para companhia fechada com PL inferior a R$ 2 milhões; DVA obrigatória para companhia aberta | Lei 6.404/1976, art. 176 |

Ajuste de redação: o custeio por absorção passou a ser descrito como o método usado na contabilidade societária para estoques (CPC 16) e exigido pela legislação do IR, em vez de "exigido pela Lei 6.404".

## Acréscimos com base nas questões reais da Cesgranrio

- Seção 5: reversão de impairment com teto (CPC 01, itens 114 a 117 e 124), com o caso real da questão 41.
- Seção 6: melhor estimativa (valor esperado), contrato oneroso e obrigação sem mensuração confiável (questões 39 e 60).
- Seção 10: receita corrente e de capital (Lei 4.320, art. 11; CNU 2024, bloco 7, q. 35) e transações sem fluxo de caixa (questão 70).
- Seção 13 (nova): Contabilidade Avançada (CPC 06 R2, 15, 18, 22, 36, 46 e 48), cada tópico com exemplo real (questões 38, 40, 43, 45, 46, 47 e discursiva 4).
- Seção 14 (nova): liquidez, Du Pont, EBIT e EBITDA, EVA e MVA (questões 36, 42 e 63).
- Seção 15 (nova): "Como a Cesgranrio cobra Contabilidade", com os erros previsíveis por alternativa, normas citadas pelo número, formato do enunciado, temas recorrentes e a discursiva de Contábeis.
- Seção 12: título neutro ("As 10 armadilhas mais comuns"), sem atribuir o estilo a outras bancas.

## Conferência

Todos os números dos exemplos reais foram recalculados (equivalência de 194.240; reversão de 20.400; provisão de 223.000; retorno sobre o ativo de 15% nas duas empresas). PDF conferido: acentuação correta, nenhum resíduo de LaTeX, seções novas presentes.

## Observação fora do escopo

As caixas de dica de todas as apostilas usam faixa lateral azul, estilo do gerador `build_all_apostilas_ptbr.py`, que as diretrizes de design do laboratório vetam. Ajuste a decidir à parte, porque afeta as 21 apostilas.
