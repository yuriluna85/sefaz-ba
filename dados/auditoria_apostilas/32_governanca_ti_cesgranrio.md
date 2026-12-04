# Auditoria 32 (02/12/2026): Gestão e Governança de TI, padrão Cesgranrio

Fase E do `PLANO_MODO_CESGRANRIO.md`. Script: `dados/auditoria_apostilas/aplicar_32_governanca_ti_cesgranrio.py` (idempotente, faz a cópia do JSON antes de gravar e devolve a seção de Referências ao fim). Cópia: `apostilas_conteudo.backup_20261202_antes_governanca.json`. PDF regenerado: `Concurso SEFAZ/Apostila_Gestão_Governança_TI.pdf` (23 páginas; antes, 17 seções e cerca de 5.700 palavras; agora, 20 seções e cerca de 7.700).

Base da revisão: as questões reais da Cesgranrio no banco ligadas ao tema. BNDES 2024, Desenvolvimento 48 (Nexus), 51 (ROI), 52 (CAB e RFC) e 67 (qualidade de dados); básicas 7 e 17 (políticas públicas). CNU 2024, bloco 2, 13, 15 e 20 (governo digital). Não há no banco questão real da Cesgranrio sobre COBIT, PMBOK ou CMMI; essas partes seguem a fonte oficial.

## Erros corrigidos

| Seção | Como estava | Correção | Fonte |
|---|---|---|---|
| 3. COBIT | APO09 "Contratos de Serviço" | APO09 Acordos de Serviço; APO10 Fornecedores | COBIT 2019 Framework: Governance and Management Objectives |
| 5. ITIL | Problema como "causa raiz desconhecida" | Causa, ou causa potencial, de um ou mais incidentes; erro conhecido; três fases da prática | ITIL 4 Foundation |
| 5. ITIL | Só "habilitação de mudança" | "Controle de mudança" na Foundation de 2019 e "habilitação" nos guias de prática | ITIL 4 Foundation e guias de prática |
| 6 e 10. CPM | Folga do caminho crítico "obrigatoriamente" zero | Em geral zero; pode ser negativa com data imposta | PMBOK 6ª ed., 6.5.2.2 |
| 7. Scrum | "Líder-Servidor"; Developers "auto-organizáveis"; "papéis" | Líder que serve; Scrum Team autogerenciável; responsabilidades (accountabilities) | Scrum Guide 2020 |
| 9. CMMI | Só V2.0, maturidade de 1 a 5 | Nível 0 (Incompleto) desde a V2.0; CMMI V3.0 em abril de 2023 | CMMI Institute (ISACA) |
| 16. IN 94/2022 | "Documento de Oficialização da Demanda (DOD)"; "Análise de Riscos" | Documento de Formalização da Demanda (DFD, art. 10); Mapa de Gerenciamento de Riscos | IN SGD/ME nº 94/2022 |
| 6. PMBOK | Só 6ª e 7ª edições | 8ª edição (novembro de 2025): seis princípios e sete domínios | PMI |

Conferido e mantido: EDM e PBRM, seis princípios, sete componentes e onze fatores de design do COBIT 2019, contagem dos 40 objetivos por domínio, quatro dimensões, SVS, cadeia de valor e sete princípios da ITIL 4, 34 práticas, tipos de mudança, SLA, OLA e UC, grupos e áreas do PMBOK 6, princípios e domínios do PMBOK 7, EAP, fórmulas do EVA, pilares, artefatos e eventos do Scrum, práticas do Kanban, MPS.BR de G a A, incisos do art. 18 e do art. 6º, XXIII da Lei 14.133, arts. 106, 107 e 117, ROI, CAPEX e OPEX, FinOps, BPMN, DMN, Lean e DMAIC.

## Acréscimos

- Seção 1: governança pública (Decreto 9.203/2017, art. 3º; mecanismos do Referencial do TCU).
- Seção 3: APO14, BAI11 e MEA04; novidades do COBIT 2019 em relação ao COBIT 5 (37 processos para 40 objetivos).
- Seção 4: estágios da ITIL v3, vocabulário usado na questão 52.
- Seção 5: indicadores de mudança (CAB, RFC) e os distratores da questão 52.
- Seção 6: PMBOK 8ª edição, cálculo de folga, EPT, VNT, IDPT, variantes da ENT e exemplo resolvido.
- Seção 7: limites de tempo dos eventos e o Time de Integração Nexus (questão 48), com remissão à apostila de Engenharia de Software.
- Seção 8: valores e demais práticas do XP.
- Seção 12: vigência de até 10 anos para sistemas estruturantes de TI (Lei 14.133, art. 114).
- Seção 13: ROI da questão 51 resolvido, com o distrator de 202,40%.
- Seção 17 (nova): governança de dados pelo DAMA-DMBOK 2 (11 áreas, papéis, dimensões de qualidade; questão 67).
- Seção 18 (nova): Lei 14.129/2021; Decretos 10.332/2020, 11.260/2022, 12.069/2024 e 12.198/2024; ciclo e critérios de avaliação de políticas públicas (questões 7 e 17 das básicas; CNU 13, 15 e 20).
- Seção 19 (nova): "Como a Cesgranrio cobra Governança e Gestão de TI", com cinco padrões (caso com dado sobrando, indicador para identificar a prática, nome exato do framework, afirmação moderada entre absolutas, vocabulário de versões antigas).
- Seção 20: referências ampliadas e registro da revisão.

## A conferir

Se o Decreto 12.198/2024 revogou o Decreto 10.332/2020; regras de governo digital e de contratação de TIC da Bahia (Decreto estadual 15.404/2014, texto vigente); edição do PMBOK citada no edital da SEFAZ-BA; rótulos dos níveis de capacidade do COBIT 2019.
