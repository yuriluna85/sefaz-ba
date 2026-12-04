# Auditoria 29 (02/12/2026): Engenharia de Software, padrão Cesgranrio

Fase E do `PLANO_MODO_CESGRANRIO.md`. Script: `dados/auditoria_apostilas/aplicar_29_engenharia_software_cesgranrio.py` (idempotente, faz a cópia do JSON antes de gravar). Cópia: `apostilas_conteudo.backup_20261202_antes_engenharia_software.json`. PDF regenerado: `Concurso SEFAZ/Apostila_Engenharia_Software.pdf` (30 páginas, cerca de 8.100 palavras; antes, 24 seções e cerca de 6.700 palavras; agora, 27 seções).

Base da revisão: as 12 questões reais da Cesgranrio ligadas à apostila no banco, todas do BNDES 2024, prova de Desenvolvimento (40, 37, 39, 43, 44, 45, 46, 48, 49, 50, 56 e 59). Sete delas cobram fundamentos de programação que a apostila não tinha.

## Erros corrigidos

| Seção | Como estava | Correção | Fonte |
|---|---|---|---|
| 2. Requisitos | RNF "classificados no modelo FURPS+ (Funcionalidade, ...)" | FURPS+ classifica todos os requisitos: F é funcional, URPS+ é não funcional; classificação de Sommerville (produto, organizacionais, externos) | Grady (FURPS+); Sommerville |
| 8. Testes | Complexidade ciclomática é o "número mínimo de casos de teste para cobrir todos os ramos" | Número de caminhos do conjunto base e limite superior de testes para executar todas as instruções | Pressman, teste de caminho básico |
| 12. Qualidade | ISO/IEC 25010:2011 como vigente | Revisão de 2023 com nove características (capacidade de interação, flexibilidade, segurança contra danos) | ISO/IEC 25010:2023 |
| 19. Python | GIL "limita a execução paralela (conferir a versão)" | GIL no CPython padrão; compilação opcional sem GIL desde o 3.13 | Documentação do Python 3.13 (PEP 703) |

Conferido e mantido: modelos de processo, fases do RUP, INVEST, 14 diagramas da UML 2.5.1 e sentido das setas de include e extend, SOLID, 23 padrões GoF, restrições do REST, idempotência dos métodos HTTP, fórmula de McCabe, ordem dos tipos de coesão e de acoplamento, nove padrões GRASP, Flyway, Liquibase, Redis, fator de ajuste da APF.

## Acréscimos

- Seção 2: sete tarefas de Pressman e agrupamento de Sommerville.
- Seção 13: acoplamento de conteúdo como o pior tipo (q. 45).
- Seção 14: Mediator versus Facade (q. 43).
- Seção 19: modificadores de acesso do Java e enum público (q. 37).
- Seção 22: definições do IFPUG para EE, SE e CE pela intenção primária, relatório com agrupamento como SE (q. 40) e tabela de contribuição (ALI 7, 10, 15; AIE 5, 7, 10; EE 3, 4, 6; SE 4, 5, 7; CE 3, 4, 6).
- Seção 24 (nova): numeração e soma hexadecimal (q. 49), passagem de parâmetros (q. 59), estruturas de dados e tabela hash com colisão (q. 56), complexidade de busca e ordenação, algoritmos em grafos (q. 50), concorrência e condições de Coffman (q. 39), leitura de código Python (q. 46).
- Seção 25 (nova): Nexus com o Time de Integração Nexus (q. 48), SAFe e LeSS; Scrum básico remetido à apostila de Gestão e Governança de TI.
- Seção 26 (nova): "Como a Cesgranrio cobra Engenharia de Software", com quatro padrões (caso concreto, código para executar, nomes inventados e termos vizinhos, traço que caracteriza "unicamente").
- Seção 27: referências ampliadas e registro da revisão.

## Correção de percurso

Na primeira execução, este script e o 28 (Segurança) retiravam a seção de Referências para inserir as novas antes dela e não a devolviam. Os dois scripts foram corrigidos, o JSON foi restaurado de `apostilas_conteudo.backup_20261202_antes_seguranca.json` (as únicas apostilas diferentes do backup eram essas duas) e os scripts rodaram de novo. Segurança ficou com 21 seções (24 páginas) e Engenharia de Software com 27 (30 páginas), as duas com Referências no fim.

## A conferir

Versão do Manual de Práticas de Contagem do IFPUG que o edital adotar; se o edital da SEFAZ-BA cobra fundamentos de programação e algoritmos (o de 2022 citava linguagens e frameworks); versões de Java e Python citadas no edital.
