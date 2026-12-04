// ==========================================================================
// SEFAZ-BA 2026 PORTAL DE ESTUDOS — JAVASCRIPT FRONTEND
// ==========================================================================

// Complete syllabus structure for both tracks
const SYLLABUS_TI = [
  {
    id: "portugues",
    name: "Língua Portuguesa",
    icon: "fa-language",
    topics: [
      "Compreensão e Interpretação de Texto",
      "Ortografia Oficial e Acentuação",
      "Morfologia (Classes de Palavras e Flexões)",
      "Sintaxe da Oração e do Período",
      "Concordância Verbal e Nominal",
      "Regência Verbal e Nominal",
      "Uso do Sinal Indicativo de Crase",
      "Pontuação e Articulação de Ideias"
    ]
  },
  {
    id: "dir_adm",
    name: "Direito Administrativo",
    icon: "fa-gavel",
    topics: [
      "Organização Administrativa e Terceiro Setor",
      "Agentes Públicos e Regime Jurídico",
      "Poderes da Administração Pública",
      "Ato Administrativo (Requisitos, Atributos, Extinção)",
      "Licitações e Contratos Administrativos (Lei 14.133/2021)",
      "Controle da Administração Pública",
      "Responsabilidade Civil do Estado"
    ]
  },
  {
    id: "dir_const",
    name: "Direito Constitucional",
    icon: "fa-shield-halved",
    topics: [
      "Direitos e Garantias Fundamentais",
      "Organização Político-Administrativa do Estado",
      "Poder Executivo (Atribuições e Responsabilidades)",
      "Poder Legislativo (Processo Legislativo e Fiscalização)",
      "Poder Judiciário e Funções Essenciais à Justiça",
      "Ordem Econômica e Financeira"
    ]
  },
  {
    id: "dir_trib",
    name: "Direito Tributário",
    icon: "fa-coins",
    topics: [
      "Sistema Tributário Nacional na CF/88",
      "Código Tributário Nacional (CTN)",
      "Tributos: Conceitos, Espécies e Classificações",
      "Competência e Capacidade Tributária",
      "Limitações Constitucionais ao Poder de Tributar",
      "Crédito Tributário: Constituição, Suspensão, Extinção, Exclusão",
      "Garantias e Privilégios do Crédito Tributário",
      "Administração Tributária (Fiscalização, Sigilo, Dívida Ativa)"
    ]
  },
  {
    id: "contabilidade",
    name: "Contabilidade Geral",
    icon: "fa-calculator",
    topics: [
      "Conceitos, Objetivos e Campo de Atuação",
      "Patrimônio: Componentes, Ativo, Passivo e PL",
      "Contas e Plano de Contas, Método das Partidas Dobradas",
      "Fatos Contábeis e Lançamentos de Escrituração",
      "Balanço Patrimonial (Critérios de Avaliação e Estrutura)",
      "Demonstração do Resultado do Exercício (DRE)",
      "Demonstração dos Fluxos de Caixa (DFC) e DVA"
    ]
  },
  {
    id: "rlm_estatistica",
    name: "Estatística e RLM",
    icon: "fa-chart-pie",
    topics: [
      "Lógica Proposicional e Argumentação Lógica",
      "Diagramas Lógicos e Resolução de Problemas",
      "Estatística Descritiva: Média, Mediana, Moda",
      "Medidas de Dispersão: Variância e Desvio Padrão",
      "Probabilidade e Distribuições Teóricas (Binomial, Normal)"
    ]
  },
  {
    id: "igualdade_racial",
    name: "Igualdade Racial e Gênero",
    icon: "fa-people-group",
    topics: [
      "Estatuto da Igualdade Racial da Bahia (Lei Estadual 13.182/2014)",
      "Políticas de Ações Afirmativas e Combate ao Racismo Institucional"
    ]
  },
  {
    id: "gestao_ti",
    name: "Gestão e Governança de TI",
    icon: "fa-diagram-project",
    topics: [
      "COBIT 2019: Princípios, Objetivos de Governança e Processos",
      "ITIL v4: Conceitos-Chave e Sistema de Valor de Serviço",
      "DAMA-DMBOK v2: Governança, Qualidade e Arquitetura de Dados",
      "Gestão de Projetos (PMBOK v7) e Metodologias Ágeis (Scrum, Kanban)"
    ]
  },
  {
    id: "eng_software",
    name: "Engenharia de Software e APIs",
    icon: "fa-cubes",
    topics: [
      "Ciclos de Vida de Desenvolvimento de Software",
      "Engenharia de Requisitos e Casos de Uso",
      "Padrões de Projeto (Design Patterns) Comuns",
      "Modelagem de Processos Organizacionais (BPMN v2)",
      "Arquitetura de APIs RESTful e Padrão de Microserviços"
    ]
  },
  {
    id: "banco_dados",
    name: "Banco de Dados & BI",
    icon: "fa-database",
    topics: [
      "Modelagem Conceitual (Entidade-Relacionamento), Lógica e Física",
      "Bancos de Dados Relacionais vs NoSQL (Key-Value, Documentos)",
      "Linguagem SQL Avançada: DDL, DML, Subqueries, JOINS, Indexes",
      "Data Warehouse: Modelagem Dimensional (Star e Snowflake Schema)",
      "Processos de Extração, Transformação e Carga (ETL)"
    ]
  },
  {
    id: "ciencia_dados",
    name: "Ciência de Dados & Big Data",
    icon: "fa-brain",
    topics: [
      "Arquiteturas de Big Data (Hadoop, MapReduce, Spark)",
      "Mineração de Dados: Regras de Associação, Clusterização",
      "Algoritmos de Machine Learning (Árvores de Decisão, Regressões)",
      "Bibliotecas de Análise em Python (Pandas, NumPy, Scikit-learn)"
    ]
  },
  {
    id: "seguranca_ti",
    name: "Segurança da Informação",
    icon: "fa-key",
    topics: [
      "Normas ABNT NBR ISO/IEC 27001 e ISO/IEC 27002",
      "Princípios de Criptografia Simétrica, Assíncrona e Hash",
      "Assinatura Digital e Infraestrutura de Chaves Públicas (ICP-Brasil)",
      "Lei Geral de Proteção de Dados (LGPD — Lei 13.709/2018)",
      "Segurança em Nuvem e Gerenciamento de Vulnerabilidades"
    ]
  },
  {
    id: "auditoria_ti",
    name: "Auditoria de TI",
    icon: "fa-magnifying-glass-chart",
    topics: [
      "Carreira e Atribuições do Auditor Fiscal na Especialidade TI",
      "Gestão e Fiscalização de Contratos de TI (Lei 14.133/2021)",
      "Governança de Sistemas Críticos de Arrecadação e Benefícios Fiscais",
      "Técnicas de Auditoria Assistida por Computador (TAACs)",
      "Auditoria de Controles Gerais de TI e Segurança de Sistemas"
    ]
  }
];

const SYLLABUS_BROTHER = [
  {
    id: "portugues",
    name: "Língua Portuguesa",
    icon: "fa-language",
    topics: [
      "Compreensão e Interpretação de Texto",
      "Ortografia Oficial e Acentuação",
      "Morfologia (Classes de Palavras e Flexões)",
      "Sintaxe da Oração e do Período",
      "Concordância Verbal e Nominal",
      "Regência Verbal e Nominal",
      "Uso do Sinal Indicativo de Crase",
      "Pontuação e Articulação de Ideias"
    ]
  },
  {
    id: "dir_adm",
    name: "Direito Administrativo",
    icon: "fa-gavel",
    topics: [
      "Organização Administrativa e Terceiro Setor",
      "Agentes Públicos e Regime Jurídico",
      "Poderes da Administração Pública",
      "Ato Administrativo (Requisitos, Atributos, Extinção)",
      "Licitações e Contratos Administrativos (Lei 14.133/2021)",
      "Controle da Administração Pública",
      "Responsabilidade Civil do Estado"
    ]
  },
  {
    id: "dir_const",
    name: "Direito Constitucional",
    icon: "fa-shield-halved",
    topics: [
      "Direitos e Garantias Fundamentais",
      "Organização Político-Administrativa do Estado",
      "Poder Executivo (Atribuições e Responsabilidades)",
      "Poder Legislativo (Processo Legislativo e Fiscalização)",
      "Poder Judiciário e Funções Essenciais à Justiça",
      "Ordem Econômica e Financeira"
    ]
  },
  {
    id: "dir_trib",
    name: "Direito Tributário",
    icon: "fa-coins",
    topics: [
      "Sistema Tributário Nacional na CF/88",
      "Código Tributário Nacional (CTN)",
      "Tributos: Conceitos, Espécies e Classificações",
      "Competência e Capacidade Tributária",
      "Limitações Constitucionais ao Poder de Tributar",
      "Crédito Tributário: Constituição, Suspensão, Extinção, Exclusão",
      "Garantias e Privilégios do Crédito Tributário",
      "Administração Tributária (Fiscalização, Sigilo, Dívida Ativa)"
    ]
  },
  {
    id: "contabilidade",
    name: "Contabilidade Geral",
    icon: "fa-calculator",
    topics: [
      "Conceitos, Objetivos e Campo de Atuação",
      "Patrimônio: Componentes, Ativo, Passivo e PL",
      "Contas e Plano de Contas, Método das Partidas Dobradas",
      "Fatos Contábeis e Lançamentos de Escrituração",
      "Balanço Patrimonial (Critérios de Avaliação e Estrutura)",
      "Demonstração do Resultado do Exercício (DRE)",
      "Demonstração dos Fluxos de Caixa (DFC) e DVA"
    ]
  },
  {
    id: "rlm_estatistica",
    name: "Estatística e RLM",
    icon: "fa-chart-pie",
    topics: [
      "Lógica Proposicional e Argumentação Lógica",
      "Diagramas Lógicos e Resolução de Problemas",
      "Estatística Descritiva: Média, Mediana, Moda",
      "Medidas de Dispersão: Variância e Desvio Padrão",
      "Probabilidade e Distribuições Teóricas (Binomial, Normal)"
    ]
  },
  {
    id: "igualdade_racial",
    name: "Igualdade Racial e Gênero",
    icon: "fa-people-group",
    topics: [
      "Estatuto da Igualdade Racial da Bahia (Lei Estadual 13.182/2014)",
      "Políticas de Ações Afirmativas e Combate ao Racismo Institucional"
    ]
  },
  {
    id: "lte_ba",
    name: "Legislação Tributária Estadual (Bahia)",
    icon: "fa-landmark",
    topics: [
      "Regulamento do ICMS da Bahia (RICMS-BA): Fato Gerador e Base de Cálculo",
      "ICMS: Substituição Tributária e Alíquotas Internas/Interestaduais",
      "Imposto sobre a Propriedade de Veículos Automotores (IPVA)",
      "Imposto sobre Transmissão Causa Mortis e Doação (ITD)",
      "Taxas de Serviços Estaduais na Bahia",
      "Processo Administrativo Fiscal da Bahia (PAF — Decreto 7.629/99)",
      "Cadastro Geral e Livros Fiscais da Bahia"
    ]
  },
  {
    id: "auditoria_fiscal",
    name: "Auditoria Fiscal",
    icon: "fa-magnifying-glass-arrow-right",
    topics: [
      "Normas Brasileiras de Auditoria (NBC TA)",
      "Técnicas e Procedimentos de Auditoria de Estoques e Caixa",
      "Auditoria de Livros Fiscais e Cruzamento de Dados (SPED)",
      "Amostragem em Auditoria e Relatórios de Parecer Fiscal"
    ]
  },
  {
    id: "financas_publicas",
    name: "Finanças Públicas e Orçamento",
    icon: "fa-scale-balanced",
    topics: [
      "Lei de Responsabilidade Fiscal (LRF — LC 101/2000)",
      "Instrumentos Orçamentários: PPA, LDO e LOA",
      "Classificação da Receita e Despesa Pública",
      "Créditos Adicionais e Estágios da Despesa",
      "Controle Interno e Tribunais de Contas"
    ]
  }
];

// New Syllabus Databases
const SYLLABUS_RFB_AUDITOR = [
  {
    id: "portugues",
    name: "Língua Portuguesa",
    icon: "fa-language",
    topics: [
      "Compreensão e Interpretação de Texto",
      "Ortografia Oficial e Acentuação",
      "Morfologia (Classes de Palavras e Flexões)",
      "Sintaxe da Oração e do Período",
      "Concordância Verbal e Nominal",
      "Regência Verbal e Nominal",
      "Uso do Sinal Indicativo de Crase",
      "Pontuação e Articulação de Ideias"
    ]
  },
  {
    id: "dir_adm",
    name: "Direito Administrativo",
    icon: "fa-gavel",
    topics: [
      "Organização Administrativa e Terceiro Setor",
      "Agentes Públicos e Regime Jurídico",
      "Poderes da Administração Pública",
      "Ato Administrativo (Requisitos, Atributos, Extinção)",
      "Licitações e Contratos Administrativos (Lei 14.133/2021)",
      "Controle da Administração Pública",
      "Responsabilidade Civil do Estado"
    ]
  },
  {
    id: "dir_const",
    name: "Direito Constitucional",
    icon: "fa-shield-halved",
    topics: [
      "Direitos e Garantias Fundamentais",
      "Organização Político-Administrativa do Estado",
      "Poder Executivo (Atribuições e Responsabilidades)",
      "Poder Legislativo (Processo Legislativo e Fiscalização)",
      "Poder Judiciário e Funções Essenciais à Justiça",
      "Ordem Econômica e Financeira"
    ]
  },
  {
    id: "dir_trib",
    name: "Direito Tributário",
    icon: "fa-coins",
    topics: [
      "Sistema Tributário Nacional na CF/88",
      "Código Tributário Nacional (CTN)",
      "Tributos: Conceitos, Espécies e Classificações",
      "Competência e Capacidade Tributária",
      "Limitações Constitucionais ao Poder de Tributar",
      "Crédito Tributário: Constituição, Suspensão, Extinção, Exclusão",
      "Garantias e Privilégios do Crédito Tributário",
      "Administração Tributária (Fiscalização, Sigilo, Dívida Ativa)"
    ]
  },
  {
    id: "contabilidade",
    name: "Contabilidade Geral",
    icon: "fa-calculator",
    topics: [
      "Conceitos, Objetivos e Campo de Atuação",
      "Patrimônio: Componentes, Ativo, Passivo e PL",
      "Contas e Plano de Contas, Método das Partidas Dobradas",
      "Fatos Contábeis e Lançamentos de Escrituração",
      "Balanço Patrimonial (Critérios de Avaliação e Estrutura)",
      "Demonstração do Resultado do Exercício (DRE)",
      "Demonstração dos Fluxos de Caixa (DFC) e DVA"
    ]
  },
  {
    id: "rlm_estatistica",
    name: "Estatística e RLM",
    icon: "fa-chart-pie",
    topics: [
      "Lógica Proposicional e Argumentação Lógica",
      "Diagramas Lógicos e Resolução de Problemas",
      "Estatística Descritiva: Média, Mediana, Moda",
      "Medidas de Dispersão: Variância e Desvio Padrão",
      "Probabilidade e Distribuições Teóricas (Binomial, Normal)"
    ]
  },
  {
    id: "auditoria",
    name: "Auditoria",
    icon: "fa-magnifying-glass-arrow-right",
    topics: [
      "Normas Brasileiras de Auditoria (NBC TA)",
      "Técnicas e Procedimentos de Auditoria de Estoques e Caixa",
      "Auditoria de Livros Fiscais e Cruzamento de Dados (SPED)",
      "Amostragem em Auditoria e Relatórios de Parecer Fiscal"
    ]
  },
  {
    id: "ingles",
    name: "Língua Inglesa",
    icon: "fa-flag-usa",
    topics: [
      "Compreensão de Textos Técnicos em Inglês",
      "Vocabulário de Termos Econômicos e Tributários",
      "Estruturas Gramaticais e Coesão Textual"
    ]
  },
  {
    id: "economia_financas",
    name: "Economia e Finanças Públicas",
    icon: "fa-chart-line",
    topics: [
      "Microeconomia: Oferta, Demanda e Estruturas de Mercado",
      "Macroeconomia: Política Fiscal, Monetária e Cambial",
      "Finanças Públicas: Orçamento, Receita, Despesa e LRF",
      "Déficit Público, Dívida Pública e Financiamento do Estado"
    ]
  },
  {
    id: "adm_geral_publica",
    name: "Administração Geral e Pública",
    icon: "fa-users-gear",
    topics: [
      "Planejamento, Organização, Direção e Controle",
      "Modelos de Administração Pública: Burocrático e Gerencial",
      "Gestão de Pessoas, Gestão da Qualidade e Projetos",
      "Ética e Transparência na Gestão Pública Federal"
    ]
  },
  {
    id: "fluencia_dados",
    name: "Fluência em Dados (TI)",
    icon: "fa-database",
    topics: [
      "Conceitos de Big Data e Engenharia de Dados",
      "Bancos de Dados Relacionais e Linguagem SQL",
      "Segurança da Informação e LGPD",
      "Análise de Dados com Python e R"
    ]
  },
  {
    id: "dir_previdenciario",
    name: "Direito Previdenciário",
    icon: "fa-handshake-angle",
    topics: [
      "Seguridade Social: Origem, Princípios e Organização",
      "Regime Geral de Previdência Social (RGPS): Beneficiários",
      "Financiamento da Seguridade Social: Contribuições",
      "Decisões e Jurisprudência Previdenciária dos Tribunais Superiores"
    ]
  },
  {
    id: "leg_tributaria_fed",
    name: "Legislação Tributária Federal",
    icon: "fa-gavel",
    topics: [
      "Imposto de Renda da Pessoa Física (IRPF) e Jurídica (IRPJ)",
      "Contribuição Social sobre o Lucro Líquido (CSLL)",
      "PIS/Pasep e COFINS: Incidência Cumulativa e Não-Cumulativa",
      "Imposto sobre Produtos Industrializados (IPI)",
      "Processo Administrativo Fiscal Federal (Decreto 70.235/72)"
    ]
  },
  {
    id: "comercio_aduaneira",
    name: "Comércio e Legislação Aduaneira",
    icon: "fa-ship",
    topics: [
      "Teoria do Comércio Internacional e Barreiras Tarifárias",
      "Acordo Geral sobre Tarifas e Comércio (GATT) e OMC",
      "Regulamento Aduaneiro: Jurisdição e Controle",
      "Regimes Aduaneiros Especiais (Drawback, Entreposto)",
      "Valoração Aduaneira e Classificação Fiscal de Mercadorias (NCM)"
    ]
  }
];

const SYLLABUS_RFB_ANALISTA = [
  {
    id: "portugues",
    name: "Língua Portuguesa",
    icon: "fa-language",
    topics: [
      "Compreensão e Interpretação de Texto",
      "Ortografia Oficial e Acentuação",
      "Morfologia (Classes de Palavras e Flexões)",
      "Sintaxe da Oração e do Período",
      "Concordância Verbal e Nominal",
      "Regência Verbal e Nominal",
      "Uso do Sinal Indicativo de Crase",
      "Pontuação e Articulação de Ideias"
    ]
  },
  {
    id: "rlm_estatistica",
    name: "Estatística e RLM",
    icon: "fa-chart-pie",
    topics: [
      "Lógica Proposicional e Argumentação Lógica",
      "Diagramas Lógicos e Resolução de Problemas",
      "Estatística Descritiva: Média, Mediana, Moda",
      "Medidas de Dispersão: Variância e Desvio Padrão",
      "Probabilidade e Distribuições Teóricas (Binomial, Normal)"
    ]
  },
  {
    id: "contabilidade",
    name: "Contabilidade Geral",
    icon: "fa-calculator",
    topics: [
      "Conceitos, Objetivos e Campo de Atuação",
      "Patrimônio: Componentes, Ativo, Passivo e PL",
      "Contas e Plano de Contas, Método das Partidas Dobradas",
      "Fatos Contábeis e Lançamentos de Escrituração",
      "Balanço Patrimonial (Critérios de Avaliação e Estrutura)",
      "Demonstração do Resultado do Exercício (DRE)",
      "Demonstração dos Fluxos de Caixa (DFC) e DVA"
    ]
  },
  {
    id: "adm_geral_publica",
    name: "Administração Geral e Pública",
    icon: "fa-users-gear",
    topics: [
      "Planejamento, Organização, Direção e Controle",
      "Modelos de Administração Pública: Burocrático e Gerencial",
      "Gestão de Pessoas, Gestão da Qualidade e Projetos",
      "Ética e Transparência na Gestão Pública Federal"
    ]
  },
  {
    id: "fluencia_dados",
    name: "Fluência em Dados (TI)",
    icon: "fa-database",
    topics: [
      "Conceitos de Big Data e Engenharia de Dados",
      "Bancos de Dados Relacionais e Linguagem SQL",
      "Segurança da Informação e LGPD",
      "Análise de Dados com Python e R"
    ]
  },
  {
    id: "dir_adm",
    name: "Direito Administrativo",
    icon: "fa-gavel",
    topics: [
      "Organização Administrativa e Terceiro Setor",
      "Agentes Públicos e Regime Jurídico",
      "Poderes da Administração Pública",
      "Ato Administrativo (Requisitos, Atributos, Extinção)",
      "Licitações e Contratos Administrativos (Lei 14.133/2021)",
      "Controle da Administração Pública",
      "Responsabilidade Civil do Estado"
    ]
  },
  {
    id: "dir_const",
    name: "Direito Constitucional",
    icon: "fa-shield-halved",
    topics: [
      "Direitos e Garantias Fundamentais",
      "Organização Político-Administrativa do Estado",
      "Poder Executivo (Atribuições e Responsabilidades)",
      "Poder Legislativo (Processo Legislativo e Fiscalização)",
      "Poder Judiciário e Funções Essenciais à Justiça",
      "Ordem Econômica e Financeira"
    ]
  },
  {
    id: "dir_trib_fed",
    name: "Direito Tributário e Legislação Federal",
    icon: "fa-coins",
    topics: [
      "Sistema Tributário Nacional na CF/88",
      "Crédito Tributário no CTN: Constituição, Extinção, Exclusão",
      "Imposto de Renda (IR) e Imposto sobre Produtos Industrializados (IPI)",
      "Contribuições Federais (PIS, COFINS, CSLL)",
      "Processo Administrativo Fiscal Federal (Decreto 70.235/72)"
    ]
  },
  {
    id: "leg_aduaneira",
    name: "Legislação Aduaneira",
    icon: "fa-ship",
    topics: [
      "Controle Aduaneiro de Veículos e Mercadorias",
      "Imposto de Importação (II) e Imposto de Exportação (IE)",
      "Infrações e Penalidades na Legislação Aduaneira"
    ]
  }
];

const SYLLABUS_BACEN_AUDITOR = [
  {
    id: "portugues",
    name: "Língua Portuguesa",
    icon: "fa-language",
    topics: [
      "Compreensão e Interpretação de Texto",
      "Ortografia Oficial e Acentuação",
      "Morfologia (Classes de Palavras e Flexões)",
      "Sintaxe da Oração e do Período",
      "Concordância Verbal e Nominal",
      "Regência Verbal e Nominal",
      "Uso do Sinal Indicativo de Crase",
      "Pontuação e Articulação de Ideias"
    ]
  },
  {
    id: "dir_adm",
    name: "Direito Administrativo",
    icon: "fa-gavel",
    topics: [
      "Organização Administrativa e Terceiro Setor",
      "Agentes Públicos e Regime Jurídico",
      "Poderes da Administração Pública",
      "Ato Administrativo (Requisitos, Atributos, Extinção)",
      "Licitações e Contratos Administrativos (Lei 14.133/2021)",
      "Controle da Administração Pública",
      "Responsabilidade Civil do Estado"
    ]
  },
  {
    id: "economia",
    name: "Macro e Microeconomia",
    icon: "fa-chart-line",
    topics: [
      "Teoria do Consumidor e Teoria da Firma",
      "Estruturas de Mercado: Monopólio e Oligopólio",
      "Contabilidade Nacional e Determinação da Renda",
      "Políticas Macroeconômicas (Fiscal, Monetária, Cambial)",
      "Modelos Macroeconômicos (IS-LM, OA-DA)"
    ]
  },
  {
    id: "estatistica_logica",
    name: "Lógica e Estatística",
    icon: "fa-chart-pie",
    topics: [
      "Lógica Proposicional e Argumentação Lógica",
      "Estatística Descritiva: Média, Mediana, Moda",
      "Medidas de Dispersão: Variância e Desvio Padrão",
      "Amostragem, Probabilidade e Distribuição Normal"
    ]
  },
  {
    id: "ciencia_dados",
    name: "Ciência de Dados",
    icon: "fa-brain",
    topics: [
      "Arquiteturas de Big Data (Hadoop, MapReduce, Spark)",
      "Mineração de Dados: Regras de Associação, Clusterização",
      "Algoritmos de Machine Learning (Árvores de Decisão, Regressões)",
      "Bibliotecas de Análise em Python (Pandas, NumPy, Scikit-learn)"
    ]
  },
  {
    id: "seguranca_ti",
    name: "Segurança da Informação",
    icon: "fa-key",
    topics: [
      "Normas ABNT NBR ISO/IEC 27001 e ISO/IEC 27002",
      "Princípios de Criptografia Simétrica, Assíncrona e Hash",
      "Assinatura Digital e Infraestrutura de Chaves Públicas (ICP-Brasil)",
      "Lei Geral de Proteção de Dados (LGPD — Lei 13.709/2018)"
    ]
  },
  {
    id: "eng_software",
    name: "Engenharia de Software",
    icon: "fa-cubes",
    topics: [
      "Ciclos de Vida de Desenvolvimento de Software",
      "Engenharia de Requisitos e Casos de Uso",
      "Padrões de Projeto (Design Patterns) Comuns",
      "Arquitetura de APIs RESTful e Padrão de Microserviços"
    ]
  },
  {
    id: "infraestrutura_ti",
    name: "Infraestrutura em TI",
    icon: "fa-server",
    topics: [
      "Arquitetura de Computadores e Sistemas Operacionais (Linux, Windows Server)",
      "Protocolos de Redes de Computadores (TCP/IP, DNS, HTTP)",
      "Virtualização, Computação em Nuvem e Contêineres (Docker, Kubernetes)"
    ]
  },
  {
    id: "banco_dados",
    name: "Banco de Dados & BI",
    icon: "fa-database",
    topics: [
      "Modelagem Conceitual (Entidade-Relacionamento), Lógica e Física",
      "Bancos de Dados Relacionais vs NoSQL",
      "Linguagem SQL: DDL, DML, Subqueries, JOINS, Indexes",
      "Processos de Extração, Transformação e Carga (ETL)"
    ]
  },
  {
    id: "gestao_ti",
    name: "Gestão de TI",
    icon: "fa-diagram-project",
    topics: [
      "COBIT 2019: Princípios, Objetivos de Governança e Processos",
      "ITIL v4: Conceitos-Chave e Sistema de Valor de Serviço"
    ]
  }
];

const SYLLABUS_BACEN_TECNICO = [
  {
    id: "portugues",
    name: "Língua Portuguesa",
    icon: "fa-language",
    topics: [
      "Compreensão e Interpretação de Texto",
      "Ortografia Oficial e Acentuação",
      "Morfologia (Classes de Palavras e Flexões)",
      "Sintaxe da Oração e do Período",
      "Concordância Verbal e Nominal",
      "Regência Verbal e Nominal",
      "Uso do Sinal Indicativo de Crase",
      "Pontuação e Articulação de Ideias"
    ]
  },
  {
    id: "rlm",
    name: "Raciocínio Lógico-Matemático",
    icon: "fa-calculator",
    topics: [
      "Lógica Proposicional e Argumentação Lógica",
      "Equações e Sistemas de Primeiro e Segundo Grau",
      "Porcentagem, Juros Simples e Compostos",
      "Análise Combinatória e Probabilidade Básica"
    ]
  },
  {
    id: "dir_adm",
    name: "Direito Administrativo",
    icon: "fa-gavel",
    topics: [
      "Organização Administrativa e Terceiro Setor",
      "Agentes Públicos e Regime Jurídico",
      "Poderes da Administração Pública",
      "Ato Administrativo (Requisitos, Atributos, Extinção)"
    ]
  },
  {
    id: "dir_const",
    name: "Direito Constitucional",
    icon: "fa-shield-halved",
    topics: [
      "Direitos e Garantias Fundamentais",
      "Organização Político-Administrativa do Estado",
      "Poder Executivo (Atribuições e Responsabilidades)"
    ]
  },
  {
    id: "nocoes_economia",
    name: "Noções de Economia",
    icon: "fa-chart-line",
    topics: [
      "Microeconomia: Oferta, Demanda e Equilíbrio de Mercado",
      "Macroeconomia: Inflação, PIB e Desemprego",
      "Sistema Financeiro Nacional e Banco Central"
    ]
  },
  {
    id: "atendimento_vendas",
    name: "Atendimento e Vendas",
    icon: "fa-comments",
    topics: [
      "Técnicas de Vendas e Negociação no Setor Financeiro",
      "Ética e Ouvidoria no Atendimento ao Cidadão"
    ]
  }
];

// App State
let activeCertame = 'sefaz'; // 'sefaz', 'rfb', 'bacen'

let appState = {
  user_ti: {
    checked: []
  },
  user_brother: {
    checked: []
  }
};

// Total Topics count for statistics (dynamic variables)
let activeTotalTiTopics = SYLLABUS_TI.reduce((acc, curr) => acc + curr.topics.length, 0);
let activeTotalBrotherTopics = SYLLABUS_BROTHER.reduce((acc, curr) => acc + curr.topics.length, 0);

// Initialize Dashboard
document.addEventListener("DOMContentLoaded", () => {
  setupTabs();
  calculateCountdown();
  renderSyllabus();
  loadProgress();
  loadLocalFiles();
  loadQuestions();
  loadNews();
  if (typeof gamifOnAppOpen === "function") gamifOnAppOpen();
});

// Mapeia o certame ativo (seletor global) para a tag gravada pelo fetch_news.py
const CERTAME_PARA_TAG_NOTICIA = {
  sefaz: "SEFAZ-BA",
  rfb: "Receita Federal",
  bacen: "Banco Central"
};

const NEWS_TAG_COLORS = {
  "SEFAZ-BA": "#3E9A2D",       // Verde oficial do IF Baiano / Sefaz
  "Receita Federal": "#06b6d4", // Cyan
  "Banco Central": "#8b5cf6"    // Purple
};

let allNewsData = [];

// Busca o JSON de notícias uma única vez e guarda em cache local (allNewsData)
function loadNews() {
  const container = document.getElementById("news-timeline-container");
  if (!container) return;

  fetch('static/news_data.json')
    .then(res => {
      if (!res.ok) throw new Error("News JSON not found");
      return res.json();
    })
    .then(data => {
      allNewsData = Array.isArray(data) ? data : [];
      renderNewsTimeline();
    })
    .catch(err => {
      console.log("Using default static timeline for news (local news data not populated yet).");
    });
}

// Renderiza apenas as notícias da tag correspondente ao concurso selecionado no topo (activeCertame)
function renderNewsTimeline() {
  const container = document.getElementById("news-timeline-container");
  if (!container) return;

  const tagAlvo = CERTAME_PARA_TAG_NOTICIA[activeCertame];
  const noticiasFiltradas = allNewsData.filter(item => item.tag === tagAlvo);

  if (noticiasFiltradas.length === 0) {
    container.innerHTML = `
      <div class="empty-state" style="padding: 24px 12px;">
        <i class="fa-solid fa-newspaper text-cyan"></i> Nenhuma novidade registrada ainda para este concurso.
      </div>
    `;
    return;
  }

  container.innerHTML = noticiasFiltradas.slice(0, 5).map(item => {
    let displayDate = "";
    try {
      const date = new Date(item.pubDate);
      displayDate = date.toLocaleDateString('pt-BR', { day: '2-digit', month: 'short' });
    } catch (e) {
      displayDate = item.pubDate;
    }

    const color = NEWS_TAG_COLORS[item.tag] || "#06b6d4";

    return `
      <div class="timeline-item">
        <div class="tl-badge active" style="background-color: ${color}; border-color: ${color};"><i class="fa-solid fa-newspaper" style="font-size: 12px; color: #fff;"></i></div>
        <div class="tl-content">
          <span class="tl-date" style="display: flex; align-items: center; gap: 8px;">
            ${displayDate}
            <span class="quiz-badge" style="font-size: 9px; padding: 2px 6px; border-color: ${color}; color: ${color}; border-style: solid; border-width: 1px; border-radius: 4px;">${item.tag}</span>
          </span>
          <h4 style="margin: 6px 0 4px 0;"><a href="${item.link}" target="_blank" style="color:#fff; text-decoration:none; font-weight: 600;">${item.title}</a></h4>
          <p style="font-size:12px; color:var(--text-muted); margin:0;">Fonte: ${item.source} | Capturado em: ${item.fetchedAt.split(' ')[0]}</p>
        </div>
      </div>
    `;
  }).join('');
}

// Setup Page Tabs
function setupTabs() {
  const navItems = document.querySelectorAll(".nav-item");
  const tabContents = document.querySelectorAll(".tab-content");

  navItems.forEach(item => {
    item.addEventListener("click", () => {
      // Remove active from all items
      navItems.forEach(nav => nav.classList.remove("active"));
      tabContents.forEach(tab => tab.classList.remove("active"));

      // Set current active
      item.classList.add("active");
      const tabId = item.getAttribute("data-tab");
      document.getElementById(tabId).classList.add("active");

      // Update header title
      const titleMapping = {
        "dashboard": "Painel Geral",
        "trilhas": "Trilhas de Estudo",
        "videoaulas": "Videoaulas & Dicas",
        "materiais": "Materiais de Apoio Local",
        "cronograma": "Cronograma Semanal",
        "simulados": "Simulados Interativos",
        "treino-ce": "Treino Certo/Errado",
        "glossario": "Glossário de Siglas (Contabilidade & Auditoria)",
        "remuneracoes": "Comparativo de Remunerações"
      };
      document.getElementById("page-title").textContent = titleMapping[tabId];

      if (tabId === "simulados") {
        startSimulado(quizCategory);
      }
      if (tabId === "treino-ce") {
        iniciarTreinoCE(treinoCE.cargo);
      }
    });
  });
}

// Global countdown target date
let targetCountdownDate = "2026-10-31T09:00:00";

// Calculate Days remaining to tentative exam date
function calculateCountdown() {
  const targetDate = new Date(targetCountdownDate);
  const currentDate = new Date();
  const diffTime = targetDate - currentDate;
  const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24));
  
  document.getElementById("days-val").textContent = diffDays > 0 ? diffDays : 0;

  // Depois da data prevista, não deixar o painel fingindo que a previsão segue válida
  if (diffDays <= 0) {
    const descEl = document.getElementById("countdown-desc-el");
    if (descEl) descEl.textContent = "A data prevista já passou. Confira as Novidades do Concurso para a situação atual do edital.";
  }
}

// Switch Trilha subtabs inside Trilhas section
function switchTrilha(type) {
  const btnTi = document.getElementById("btn-trilha-ti");
  const btnBrother = document.getElementById("btn-trilha-brother");
  const contentTi = document.getElementById("trilha-ti-content");
  const contentBrother = document.getElementById("trilha-brother-content");

  if (type === 'ti') {
    btnTi.classList.add("active");
    btnBrother.classList.remove("active");
    contentTi.classList.add("active");
    contentBrother.classList.remove("active");
  } else {
    btnTi.classList.remove("active");
    btnBrother.classList.add("active");
    contentTi.classList.remove("active");
    contentBrother.classList.add("active");
  }
}

// Render Syllabus HTML dynamically
function renderSyllabus() {
  const containerTi = document.getElementById("accordion-ti");
  const containerBrother = document.getElementById("accordion-brother");

  // Determine active syllabus arrays
  let syllabusTi = [];
  let syllabusBrother = [];

  if (activeCertame === 'sefaz') {
    syllabusTi = SYLLABUS_TI;
    syllabusBrother = SYLLABUS_BROTHER;
  } else if (activeCertame === 'rfb') {
    syllabusTi = SYLLABUS_RFB_AUDITOR;
    syllabusBrother = SYLLABUS_RFB_ANALISTA;
  } else if (activeCertame === 'bacen') {
    syllabusTi = SYLLABUS_BACEN_AUDITOR;
    syllabusBrother = SYLLABUS_BACEN_TECNICO;
  }

  // Update dynamic totals
  activeTotalTiTopics = syllabusTi.reduce((acc, curr) => acc + curr.topics.length, 0);
  activeTotalBrotherTopics = syllabusBrother.reduce((acc, curr) => acc + curr.topics.length, 0);

  // Render TI/Auditor Track
  containerTi.innerHTML = syllabusTi.map((subject, sIdx) => {
    const topicsHtml = subject.topics.map((topic, tIdx) => {
      const topicId = `${activeCertame}-ti-${subject.id}-${tIdx}`;
      return `
        <div class="topic-item" onclick="toggleTopicCheckbox('${topicId}')">
          <div class="custom-checkbox-wrapper">
            <input type="checkbox" id="${topicId}" class="checkbox-input ti-checkbox" data-subject="${subject.id}" onchange="onCheckboxChange(event)">
            <span class="checkmark"></span>
          </div>
          <span class="topic-label">${topic}</span>
        </div>
      `;
    }).join('');

    return `
      <div class="accordion-item" id="item-${activeCertame}-ti-${subject.id}">
        <div class="accordion-header" onclick="toggleAccordion('item-${activeCertame}-ti-${subject.id}')">
          <div class="subject-info-title">
            <div class="subject-icon"><i class="fa-solid ${subject.icon}"></i></div>
            <span>${subject.name}</span>
          </div>
          <div class="subject-progress">
            <span class="subject-progress-count" id="count-${activeCertame}-ti-${subject.id}">0/${subject.topics.length}</span>
            <i class="fa-solid fa-chevron-down chevron-icon"></i>
          </div>
        </div>
        <div class="accordion-content">
          <div class="topics-list">
            ${topicsHtml}
          </div>
        </div>
      </div>
    `;
  }).join('');

  // Render Brother/Analista/Técnico Track
  containerBrother.innerHTML = syllabusBrother.map((subject, sIdx) => {
    const topicsHtml = subject.topics.map((topic, tIdx) => {
      const topicId = `${activeCertame}-br-${subject.id}-${tIdx}`;
      return `
        <div class="topic-item" onclick="toggleTopicCheckbox('${topicId}')">
          <div class="custom-checkbox-wrapper">
            <input type="checkbox" id="${topicId}" class="checkbox-input brother-checkbox" data-subject="${subject.id}" onchange="onCheckboxChange(event)">
            <span class="checkmark"></span>
          </div>
          <span class="topic-label">${topic}</span>
        </div>
      `;
    }).join('');

    return `
      <div class="accordion-item" id="item-${activeCertame}-br-${subject.id}">
        <div class="accordion-header" onclick="toggleAccordion('item-${activeCertame}-br-${subject.id}')">
          <div class="subject-info-title">
            <div class="subject-icon"><i class="fa-solid ${subject.icon}"></i></div>
            <span>${subject.name}</span>
          </div>
          <div class="subject-progress">
            <span class="subject-progress-count" id="count-${activeCertame}-br-${subject.id}">0/${subject.topics.length}</span>
            <i class="fa-solid fa-chevron-down chevron-icon"></i>
          </div>
        </div>
        <div class="accordion-content">
          <div class="topics-list">
            ${topicsHtml}
          </div>
        </div>
      </div>
    `;
  }).join('');
}

// Toggle accordion open/close state
function toggleAccordion(id) {
  const item = document.getElementById(id);
  const isActive = item.classList.contains("active");
  
  // Optional: close other accordions in the same track
  const parent = item.parentElement;
  parent.querySelectorAll(".accordion-item").forEach(acc => acc.classList.remove("active"));
  
  if (!isActive) {
    item.classList.add("active");
  }
}

// Help click on row check checkbox
function toggleTopicCheckbox(id) {
  // Prevent double trigger if clicking directly on checkbox input
  if (event.target.tagName === 'INPUT' || event.target.classList.contains('checkmark')) return;
  const checkbox = document.getElementById(id);
  if (checkbox) {
    checkbox.checked = !checkbox.checked;
    // Dispatch change event manually
    const changeEvent = new Event('change', { bubbles: true });
    checkbox.dispatchEvent(changeEvent);
  }
}

// Save checked states when checkbox is toggled
function onCheckboxChange(e) {
  updatePercentages();
  saveProgress();

  const chk = e.target;
  if (chk && typeof gamifOnTopicToggle === "function") {
    const materiaId = chk.dataset.subject || "geral";
    gamifOnTopicToggle(chk.id, chk.checked, materiaId);
    gamifProcessarEventosPendentes();

    const pctEl = chk.classList.contains("ti-checkbox") ? document.getElementById("ti-trilha-pct") : document.getElementById("brother-trilha-pct");
    if (pctEl && pctEl.textContent.trim() === "100%") {
      if (typeof gamifOnTrilhaCompleta === "function") gamifOnTrilhaCompleta();
    }
  }
}

// Update study percentages on dashboard, sidebar, and subject counters
function updatePercentages() {
  // Get all checked boxes from active and inactive certames
  const checkedTi = [];
  document.querySelectorAll(".ti-checkbox").forEach(chk => {
    if (chk.checked) {
      if (!checkedTi.includes(chk.id)) checkedTi.push(chk.id);
    }
  });
  
  if (appState.user_ti && appState.user_ti.checked) {
    appState.user_ti.checked.forEach(id => {
      if (!id.startsWith(`${activeCertame}-ti-`)) {
        if (!checkedTi.includes(id)) checkedTi.push(id);
      }
    });
  }

  // Count active checked
  const activeCheckedTi = checkedTi.filter(id => id.startsWith(`${activeCertame}-ti-`));
  const tiPct = Math.round((activeCheckedTi.length / activeTotalTiTopics) * 100) || 0;
  
  document.getElementById("ti-progress-bar").style.width = `${tiPct}%`;
  document.getElementById("ti-progress-pct-txt").textContent = `${tiPct}%`;
  document.getElementById("ti-sidebar-pct").textContent = `${tiPct}%`;
  document.getElementById("ti-trilha-pct").textContent = `${tiPct}%`;

  // Determine active syllabus arrays
  let syllabusTi = [];
  let syllabusBrother = [];

  if (activeCertame === 'sefaz') {
    syllabusTi = SYLLABUS_TI;
    syllabusBrother = SYLLABUS_BROTHER;
  } else if (activeCertame === 'rfb') {
    syllabusTi = SYLLABUS_RFB_AUDITOR;
    syllabusBrother = SYLLABUS_RFB_ANALISTA;
  } else if (activeCertame === 'bacen') {
    syllabusTi = SYLLABUS_BACEN_AUDITOR;
    syllabusBrother = SYLLABUS_BACEN_TECNICO;
  }

  // Update TI Subject counts
  syllabusTi.forEach(subject => {
    const total = subject.topics.length;
    const checked = activeCheckedTi.filter(id => id.startsWith(`${activeCertame}-ti-${subject.id}-`)).length;
    const countEl = document.getElementById(`count-${activeCertame}-ti-${subject.id}`);
    if (countEl) countEl.textContent = `${checked}/${total}`;
  });

  // 2. Brother Progress
  const checkedBrother = [];
  document.querySelectorAll(".brother-checkbox").forEach(chk => {
    if (chk.checked) {
      if (!checkedBrother.includes(chk.id)) checkedBrother.push(chk.id);
    }
  });
  
  if (appState.user_brother && appState.user_brother.checked) {
    appState.user_brother.checked.forEach(id => {
      if (!id.startsWith(`${activeCertame}-br-`)) {
        if (!checkedBrother.includes(id)) checkedBrother.push(id);
      }
    });
  }

  const activeCheckedBrother = checkedBrother.filter(id => id.startsWith(`${activeCertame}-br-`));
  const broPct = Math.round((activeCheckedBrother.length / activeTotalBrotherTopics) * 100) || 0;

  document.getElementById("brother-progress-bar").style.width = `${broPct}%`;
  document.getElementById("brother-progress-pct-txt").textContent = `${broPct}%`;
  document.getElementById("brother-sidebar-pct").textContent = `${broPct}%`;
  document.getElementById("brother-trilha-pct").textContent = `${broPct}%`;

  // Update Brother Subject counts
  syllabusBrother.forEach(subject => {
    const total = subject.topics.length;
    const checked = activeCheckedBrother.filter(id => id.startsWith(`${activeCertame}-br-${subject.id}-`)).length;
    const countEl = document.getElementById(`count-${activeCertame}-br-${subject.id}`);
    if (countEl) countEl.textContent = `${checked}/${total}`;
  });

  appState.user_ti.checked = checkedTi;
  appState.user_brother.checked = checkedBrother;
}

// Fetch user progress from server
function loadProgress() {
  const isStaticHost = window.location.hostname.includes('github.io') || window.location.protocol === 'file:';

  if (isStaticHost) {
    console.log("Static Host detected. Using localStorage for progress.");
    const localData = localStorage.getItem("sefaz_progress_data");
    if (localData) {
      try {
        const parsed = JSON.parse(localData);
        applyProgressData(parsed);
      } catch (e) {
        console.error("Error parsing localStorage progress:", e);
      }
    }
    return;
  }

  fetch('api/progress')
    .then(res => {
      if (!res.ok) throw new Error("Flask API not available");
      const contentType = res.headers.get("content-type");
      if (!contentType || !contentType.includes("application/json")) {
        throw new Error("Response is not JSON");
      }
      return res.json();
    })
    .then(data => {
      applyProgressData(data);
    })
    .catch(err => {
      console.log("Using localStorage fallback for progress (Static Host)");
      const localData = localStorage.getItem("sefaz_progress_data");
      if (localData) {
        try {
          const parsed = JSON.parse(localData);
          applyProgressData(parsed);
        } catch (e) {
          console.error("Error parsing localStorage progress:", e);
        }
      }
    });
}

// Helper to apply loaded progress to checkboxes
function applyProgressData(data) {
  appState = data;
  
  // Reset all first
  document.querySelectorAll(".checkbox-input").forEach(chk => chk.checked = false);

  if (data.user_ti && data.user_ti.checked) {
    data.user_ti.checked.forEach(id => {
      const chk = document.getElementById(id);
      if (chk) chk.checked = true;
    });
  }

  if (data.user_brother && data.user_brother.checked) {
    data.user_brother.checked.forEach(id => {
      const chk = document.getElementById(id);
      if (chk) chk.checked = true;
    });
  }

  updatePercentages();
}

// Switch Certame
function switchCertame(certame) {
  activeCertame = certame;

  // Update certame selector buttons UI
  document.querySelectorAll(".certame-btn").forEach(btn => btn.classList.remove("active"));
  const activeBtn = document.getElementById(`btn-certame-${certame}`);
  if (activeBtn) activeBtn.classList.add("active");

  // O card de banca e calendário só vale para a SEFAZ-BA, única com banca já definida
  const bancaCard = document.getElementById("banca-card");
  if (bancaCard) bancaCard.hidden = certame !== 'sefaz';

  // Update Hero Card details dynamically
  const heroTitle = document.getElementById("hero-title");
  const heroDesc = document.getElementById("hero-desc");
  const heroStatTi = document.getElementById("hero-stat-ti");
  const heroLabelTi = document.getElementById("hero-label-ti");
  const heroStatBrother = document.getElementById("hero-stat-brother");
  const heroLabelBrother = document.getElementById("hero-label-brother");
  const heroStatSalary = document.getElementById("hero-stat-salary");
  const statusPillText = document.getElementById("status-pill-text");
  const countdownTitleEl = document.getElementById("countdown-title-el");
  const countdownDescEl = document.getElementById("countdown-desc-el");

  // Update track selector labels and descriptions based on active certame
  const labelTi = document.getElementById("label-trilha-ti");
  const labelBrother = document.getElementById("label-trilha-brother");
  const headingTi = document.getElementById("heading-trilha-ti");
  const descTi = document.getElementById("desc-trilha-ti");
  const headingBrother = document.getElementById("heading-trilha-brother");
  const descBrother = document.getElementById("desc-trilha-brother");

  if (certame === 'sefaz') {
    if (heroTitle) heroTitle.textContent = "Rumo à SEFAZ-BA 2026";
    if (heroDesc) heroDesc.innerHTML = "Uma oportunidade histórica com <strong>200 vagas</strong> previstas e banca definida: <strong>Fundação Cesgranrio</strong>. Prepare-se estrategicamente para Auditor Fiscal (Especialidade TI) e Agente de Tributos Estaduais (Qualquer Formação).";
    if (heroStatTi) heroStatTi.textContent = "100";
    if (heroLabelTi) heroLabelTi.textContent = "Vagas Auditor (TI e outra área)";
    if (heroStatBrother) heroStatBrother.textContent = "100";
    if (heroLabelBrother) heroLabelBrother.textContent = "Vagas Agente (Qualquer Graduação)";
    if (heroStatSalary) heroStatSalary.textContent = "R$ 33,8k";
    if (statusPillText) statusPillText.textContent = "Banca: Cesgranrio";
    if (countdownTitleEl) countdownTitleEl.textContent = "Previsão do Edital";
    if (countdownDescEl) countdownDescEl.textContent = "Edital previsto até outubro de 2026; provas até janeiro de 2027.";
    targetCountdownDate = "2026-10-31T09:00:00";

    if (labelTi) labelTi.textContent = "Trilha Auditor Fiscal (Tecnologia da Informação)";
    if (labelBrother) labelBrother.textContent = "Trilha Agente de Tributos (Qualquer Formação)";
    if (headingTi) headingTi.textContent = "Trilha de Estudos: Auditor Fiscal - TI";
    if (descTi) descTi.textContent = "Contempla as disciplinas de conhecimentos gerais (peso fiscal) e as específicas de TI.";
    if (headingBrother) headingBrother.textContent = "Trilha de Estudos: Agente de Tributos Estaduais";
    if (descBrother) descBrother.textContent = "Focada em qualquer formação acadêmica, com forte peso em Legislação Tributária da Bahia (LTE) e Auditoria.";
  } else if (certame === 'rfb') {
    if (heroTitle) heroTitle.textContent = "Rumo à Receita Federal 2026";
    if (heroDesc) heroDesc.innerHTML = "Concurso nacional autorizado com remunerações excelentes. Estude as disciplinas federais para Auditor-Fiscal e Analista-Tributário de forma integrada.";
    if (heroStatTi) heroStatTi.textContent = "30";
    if (heroLabelTi) heroLabelTi.textContent = "Vagas Auditor-Fiscal";
    if (heroStatBrother) heroStatBrother.textContent = "116";
    if (heroLabelBrother) heroLabelBrother.textContent = "Vagas Analista-Tributário";
    if (heroStatSalary) heroStatSalary.textContent = "R$ 35,6k";
    if (statusPillText) statusPillText.textContent = "Autorizado (146 vagas)";
    if (countdownTitleEl) countdownTitleEl.textContent = "Publicação do Edital";
    if (countdownDescEl) countdownDescEl.textContent = "Edital previsto para até janeiro de 2027.";
    targetCountdownDate = "2026-12-20T09:00:00";

    if (labelTi) labelTi.textContent = "Trilha Auditor-Fiscal da Receita";
    if (labelBrother) labelBrother.textContent = "Trilha Analista-Tributário da Receita";
    if (headingTi) headingTi.textContent = "Trilha de Estudos: Auditor-Fiscal (RFB)";
    if (descTi) descTi.textContent = "Direcionada ao edital federal de Auditor, abrangendo Legislação Aduaneira e Tributária Federal.";
    if (headingBrother) headingBrother.textContent = "Trilha de Estudos: Analista-Tributário (RFB)";
    if (descBrother) descBrother.textContent = "Focada nas matérias gerais e específicas de nível federal para o cargo de Analista.";
  } else if (certame === 'bacen') {
    if (heroTitle) heroTitle.textContent = "Rumo ao Banco Central 2026";
    if (heroDesc) heroDesc.innerHTML = "Certame federal de alta relevância com regime de subsídio e alta valorização. Prepare-se para Auditor (TI/Economia) e Técnico do Banco Central.";
    if (heroStatTi) heroStatTi.textContent = "100";
    if (heroLabelTi) heroLabelTi.textContent = "Vagas Auditor (TI/Eco)";
    if (heroStatBrother) heroStatBrother.textContent = "50";
    if (heroLabelBrother) heroLabelBrother.textContent = "Vagas Técnico (Nível Médio)";
    if (heroStatSalary) heroStatSalary.textContent = "R$ 21,1k";
    if (statusPillText) statusPillText.textContent = "Autorizado (170 vagas)";
    if (countdownTitleEl) countdownTitleEl.textContent = "Publicação do Edital";
    if (countdownDescEl) countdownDescEl.textContent = "Edital previsto para o segundo semestre de 2026.";
    targetCountdownDate = "2026-12-15T09:00:00";

    if (labelTi) labelTi.textContent = "Trilha Auditor (Tecnologia da Informação)";
    if (labelBrother) labelBrother.textContent = "Trilha Técnico do Banco Central";
    if (headingTi) headingTi.textContent = "Trilha de Estudos: Auditor do Banco Central (TI)";
    if (descTi) descTi.textContent = "Conteúdo direcionado à área de TI e inovação tecnológica do BACEN.";
    if (headingBrother) headingBrother.textContent = "Trilha de Estudos: Técnico do Banco Central (Nível Médio)";
    if (descBrother) descBrother.textContent = "Preparação para o cargo de Técnico, focando em Macro/Microeconomia básica e RLM.";
  }

  // Recalculate countdown immediately
  calculateCountdown();

  // Rerender Syllabus and restore checked states from appState
  renderSyllabus();
  
  // Re-apply checked states to newly rendered checkboxes
  if (appState.user_ti && appState.user_ti.checked) {
    appState.user_ti.checked.forEach(id => {
      const chk = document.getElementById(id);
      if (chk) chk.checked = true;
    });
  }

  if (appState.user_brother && appState.user_brother.checked) {
    appState.user_brother.checked.forEach(id => {
      const chk = document.getElementById(id);
      if (chk) chk.checked = true;
    });
  }

  // Atualiza a lista de "Novidades do Concurso" para mostrar só notícias do certame selecionado
  renderNewsTimeline();

  updatePercentages();
}

// POST current checklist progress to backend
function saveProgress() {
  // Always save to localStorage as backup
  localStorage.setItem("sefaz_progress_data", JSON.stringify(appState));

  const isStaticHost = window.location.hostname.includes('github.io') || window.location.protocol === 'file:';
  if (isStaticHost) return;

  fetch('api/progress', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify(appState)
  })
  .then(res => {
    if (!res.ok) throw new Error("Flask API write failed");
    const contentType = res.headers.get("content-type");
    if (!contentType || !contentType.includes("application/json")) {
      throw new Error("Response is not JSON");
    }
    return res.json();
  })
  .then(data => {
    console.log("Progress saved to server successfully");
  })
  .catch(err => console.log("Progress saved locally (localStorage only)"));
}

// Fetch local PDFs list from Flask API
function loadLocalFiles() {
  const container = document.getElementById("file-list");
  container.innerHTML = `
    <div class="loading-state">
      <i class="fa-solid fa-circle-notch fa-spin"></i> Carregando arquivos...
    </div>
  `;

  const STATIC_FILES = [
    { name: "Apostila_Auditoria_Fiscal.pdf", size: "52.3 KB", url: "Concurso SEFAZ/Apostila_Auditoria_Fiscal.pdf" },
    { name: "Apostila_Auditoria_Fiscal_TI.pdf", size: "30.0 KB", url: "Concurso SEFAZ/Apostila_Auditoria_Fiscal_TI.pdf" },
    { name: "Apostila_Banco_Dados_BI.pdf", size: "55.8 KB", url: "Concurso SEFAZ/Apostila_Banco_Dados_BI.pdf" },
    { name: "Apostila_Ciencia_Dados_Big_Data.pdf", size: "58.1 KB", url: "Concurso SEFAZ/Apostila_Ciencia_Dados_Big_Data.pdf" },
    { name: "Apostila_Computacao_Nuvem_AWS_Azure_GCP.pdf", size: "45.0 KB", url: "Concurso SEFAZ/Apostila_Computacao_Nuvem_AWS_Azure_GCP.pdf" },
    { name: "Apostila_Contabilidade_Geral.pdf", size: "40.6 KB", url: "Concurso SEFAZ/Apostila_Contabilidade_Geral.pdf" },
    { name: "Apostila_Direito_Administrativo.pdf", size: "39.9 KB", url: "Concurso SEFAZ/Apostila_Direito_Administrativo.pdf" },
    { name: "Apostila_Direito_Constitucional.pdf", size: "41.5 KB", url: "Concurso SEFAZ/Apostila_Direito_Constitucional.pdf" },
    { name: "Apostila_Direito_Tributário.pdf", size: "40.7 KB", url: "Concurso SEFAZ/Apostila_Direito_Tributário.pdf" },
    { name: "Apostila_Engenharia_Software.pdf", size: "65.3 KB", url: "Concurso SEFAZ/Apostila_Engenharia_Software.pdf" },
    { name: "Apostila_Estatistica_RLM.pdf", size: "53.6 KB", url: "Concurso SEFAZ/Apostila_Estatistica_RLM.pdf" },
    { name: "Apostila_Finanças_Publicas.pdf", size: "42.2 KB", url: "Concurso SEFAZ/Apostila_Finanças_Publicas.pdf" },
    { name: "Apostila_Gestão_Governança_TI.pdf", size: "51.7 KB", url: "Concurso SEFAZ/Apostila_Gestão_Governança_TI.pdf" },
    { name: "Apostila_Igualdade_Racial_Gênero.pdf", size: "35.0 KB", url: "Concurso SEFAZ/Apostila_Igualdade_Racial_Gênero.pdf" },
    { name: "Apostila_Infraestrutura_Cloud_DevOps.pdf", size: "52.7 KB", url: "Concurso SEFAZ/Apostila_Infraestrutura_Cloud_DevOps.pdf" },
    { name: "Apostila_Ingles_Tecnico_TI.pdf", size: "38.7 KB", url: "Concurso SEFAZ/Apostila_Ingles_Tecnico_TI.pdf" },
    { name: "Apostila_Legislação_Tributária_BA.pdf", size: "34.7 KB", url: "Concurso SEFAZ/Apostila_Legislação_Tributária_BA.pdf" },
    { name: "Apostila_Língua_Portuguesa.pdf", size: "35.7 KB", url: "Concurso SEFAZ/Apostila_Língua_Portuguesa.pdf" },
    { name: "Apostila_Middleware_Mensageria_Observabilidade.pdf", size: "43.8 KB", url: "Concurso SEFAZ/Apostila_Middleware_Mensageria_Observabilidade.pdf" },
    { name: "Apostila_Redes_Computadores_Telecom.pdf", size: "64.2 KB", url: "Concurso SEFAZ/Apostila_Redes_Computadores_Telecom.pdf" },
    { name: "Apostila_Segurança_Informação.pdf", size: "56.7 KB", url: "Concurso SEFAZ/Apostila_Segurança_Informação.pdf" }
  ];

  const isStaticHost = window.location.hostname.includes('github.io') || window.location.protocol === 'file:';

  if (isStaticHost) {
    container.innerHTML = `
      <div class="static-files-note" style="background-color: rgba(6, 182, 212, 0.05); border: 1px solid rgba(6, 182, 212, 0.15); padding: 12px; border-radius: 6px; margin-bottom: 16px; font-size: 13px; color: var(--accent-cyan); display: flex; align-items: center; gap: 8px;">
        <i class="fa-solid fa-globe"></i>
        <span>Exibindo arquivos no Modo Estático (GitHub Pages). Links de download diretos do repositório.</span>
      </div>
    ` + STATIC_FILES.map(file => `
      <div class="file-item">
        <div class="file-info">
          <i class="fa-solid fa-file-pdf file-icon"></i>
          <div class="file-details">
            <span class="file-name">${file.name}</span>
            <span class="file-meta">Tamanho: ${file.size}</span>
          </div>
        </div>
        <div class="file-actions">
          <a href="${file.url}" target="_blank" class="btn btn-secondary" style="font-size: 12.5px; padding: 6px 12px; margin-right: 8px; border-color: rgba(255,255,255,0.1);"><i class="fa-solid fa-eye"></i> Visualizar</a>
          <a href="${file.url}" download class="btn" style="font-size: 12.5px; padding: 6px 12px; background: rgba(6, 182, 212, 0.1); border-color: rgba(6, 182, 212, 0.2); color: var(--accent-cyan);"><i class="fa-solid fa-download"></i> Baixar</a>
        </div>
      </div>
    `).join('');
    return;
  }

  fetch('api/files')
    .then(res => {
      if (!res.ok) throw new Error("Flask API not available");
      const contentType = res.headers.get("content-type");
      if (!contentType || !contentType.includes("application/json")) {
        throw new Error("Response is not JSON");
      }
      return res.json();
    })
    .then(files => {
      if (files.error) {
        throw new Error(files.error);
      }
      
      if (files.length === 0) {
        container.innerHTML = `
          <div class="empty-state">
            <i class="fa-solid fa-box-open"></i> Nossos materiais não foram encontrados na pasta "Concurso SEFAZ".
          </div>
        `;
        return;
      }

      container.innerHTML = files.map(file => `
        <div class="file-item">
        <div class="file-info">
          <i class="fa-solid fa-file-pdf file-icon"></i>
          <div class="file-details">
            <span class="file-name">${file.name}</span>
            <span class="file-meta">Tamanho: ${file.size}</span>
          </div>
        </div>
        <div class="file-actions">
          <a href="${file.url}" target="_blank" class="btn btn-secondary" style="font-size: 12.5px; padding: 6px 12px; margin-right: 8px; border-color: rgba(255,255,255,0.1);"><i class="fa-solid fa-eye"></i> Visualizar</a>
          <a href="${file.url}" download class="btn" style="font-size: 12.5px; padding: 6px 12px; background: rgba(6, 182, 212, 0.1); border-color: rgba(6, 182, 212, 0.2); color: var(--accent-cyan);"><i class="fa-solid fa-download"></i> Baixar</a>
        </div>
      </div>
      `).join('');
    })
    .catch(err => {
      console.warn("Local files API not available. Using GitHub Pages static fallback.", err);
      
      container.innerHTML = `
        <div class="static-files-note" style="background-color: rgba(6, 182, 212, 0.05); border: 1px solid rgba(6, 182, 212, 0.15); padding: 12px; border-radius: 6px; margin-bottom: 16px; font-size: 13px; color: var(--accent-cyan); display: flex; align-items: center; gap: 8px;">
          <i class="fa-solid fa-globe"></i>
          <span>Exibindo arquivos no Modo Estático (GitHub Pages). Links de download diretos do repositório.</span>
        </div>
      ` + STATIC_FILES.map(file => `
        <div class="file-item">
          <div class="file-info">
            <i class="fa-solid fa-file-pdf file-icon"></i>
            <div class="file-details">
              <span class="file-name">${file.name}</span>
              <span class="file-meta">Tamanho: ${file.size}</span>
            </div>
          </div>
          <div class="file-actions">
            <a href="${file.url}" target="_blank" class="btn btn-secondary" style="font-size: 12.5px; padding: 6px 12px; margin-right: 8px; border-color: rgba(255,255,255,0.1);"><i class="fa-solid fa-eye"></i> Visualizar</a>
            <a href="${file.url}" download class="btn" style="font-size: 12.5px; padding: 6px 12px; background: rgba(6, 182, 212, 0.1); border-color: rgba(6, 182, 212, 0.2); color: var(--accent-cyan);"><i class="fa-solid fa-download"></i> Baixar</a>
          </div>
        </div>
      `).join('');
    });
}

// ==========================================================================
// SIMULADO / QUIZ LOGIC
// ==========================================================================

let allQuestions = [];
let activeQuizQuestions = [];
let currentQuestionIdx = 0;
let selectedOption = null;
let quizCategory = 'ti';
let score = { correct: 0, total: 0 };
let answerChecked = false;

// Escapa HTML (enunciados trazem <main>, XML etc.) e preserva quebras de linha
function escapeHtml(str) {
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/\n/g, "<br>");
}

// Questões disponíveis para o cargo: 'ti' = Auditor Fiscal (TI); qualquer outro valor = Agente de Tributos.
// Itens marcados como indisponíveis (figura ausente, gabarito não verificado etc.) ficam de fora.
function questionsForCargo(category) {
  const cargo = category === 'ti' ? 'auditor_ti' : 'agente';
  return allQuestions.filter(q => q.disponivel !== false && Array.isArray(q.cargos) && q.cargos.includes(cargo));
}

// Não embaralha questões cujo texto depende da posição das alternativas
// ("todas as anteriores", "I e II", "alternativa B" na explicação etc.).
const LETTER_REF = /(\b(alternativas?|op[cç][aã]o|op[cç][õo]es|letra|itens?)\s*\(?[A-E]\)?(?![a-zà-ú])|\([A-E]\)|\b(todas as (anteriores|alternativas)|nenhuma das (anteriores|alternativas)|as duas|ambas as alternativas|apenas [IV]+|somente [IV]+)\b|\b[IV]+ e [IV]+\b)/i;

// Embaralha as alternativas A-E para que a posição do gabarito não seja previsível.
// Remapeia gabarito e justificativas por alternativa. Certo/Errado nunca é embaralhado.
// Questões reais da Cesgranrio também não: a ordem das alternativas (alfabética, numérica crescente
// ou em escadinha) é traço da banca (dados/perfil_cesgranrio.md). O simulado não usa mais esta função;
// ela segue só na revisão espaçada.
function shuffleOptions(q) {
  if (isCesgranrio(q)) return q;
  const keys = Object.keys(q.options);
  if (keys.length < 3 || !keys.every(k => /^[A-H]$/.test(k))) return q;
  const texts = keys.map(k => q.options[k]).join(' ');
  const expl = [q.explanation || "", Object.values(q.option_explanations || {}).join(" ")].join(" ");
  if (LETTER_REF.test(texts) || LETTER_REF.test(expl)) return q;
  const order = keys.slice();
  for (let i = order.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [order[i], order[j]] = [order[j], order[i]];
  }
  const letters = keys.slice().sort();
  const options = {};
  const optExp = q.option_explanations ? {} : undefined;
  let correct = q.correct;
  order.forEach((oldKey, i) => {
    const newKey = letters[i];
    options[newKey] = q.options[oldKey];
    if (optExp) optExp[newKey] = q.option_explanations[oldKey];
    if (oldKey === q.correct) correct = newKey;
  });
  const out = Object.assign({}, q, { options, correct });
  if (optExp) out.option_explanations = optExp;
  return out;
}

// Garante options como { "A": "texto", ... } mesmo se o JSON trouxer lista de strings
// ou lista de { label, text } (formatos legados do banco de questões).
function normalizeQuestions(data) {
  if (!Array.isArray(data)) return [];
  return data.filter(q => q && q.options).map(q => {
    let opts = q.options;
    if (Array.isArray(opts)) {
      const letters = "ABCDEFGH";
      const out = {};
      opts.forEach((o, i) => {
        if (o && typeof o === "object") out[o.label || letters[i]] = o.text;
        else out[letters[i]] = o;
      });
      opts = out;
    }
    return Object.assign({}, q, { options: opts });
  });
}

// Fetch questions from the Flask backend API
function loadQuestions() {
  const isStaticHost = window.location.hostname.includes('github.io') || window.location.protocol === 'file:';

  if (isStaticHost) {
    console.log("Static Host detected. Fetching static JSON files directly.");
    fetch('questions.json')
      .then(res => {
        if (!res.ok) throw new Error("Static file questions.json not found");
        return res.json();
      })
      .then(data => {
        allQuestions = normalizeQuestions(data);
      })
      .catch(err2 => console.error("Error loading static questions.json:", err2));

    fetch('discursivas.json')
      .then(res => {
        if (!res.ok) throw new Error("Static file discursivas.json not found");
        return res.json();
      })
      .then(data => {
        allDiscursivas = data;
        if (currentQuizType === 'disc') {
          startDiscursiva(discursivaCategory);
        }
      })
      .catch(err2 => console.error("Error loading static discursivas.json:", err2));
    return;
  }

  fetch('api/questions')
    .then(res => {
      if (!res.ok) throw new Error("Flask API not available");
      const contentType = res.headers.get("content-type");
      if (!contentType || !contentType.includes("application/json")) {
        throw new Error("Response is not JSON");
      }
      return res.json();
    })
    .then(data => {
      allQuestions = normalizeQuestions(data);
    })
    .catch(err => {
      console.log("Using static fallback for questions.json");
      fetch('questions.json')
        .then(res => {
          if (!res.ok) throw new Error("Static file questions.json not found");
          const contentType = res.headers.get("content-type");
          if (!contentType || !contentType.includes("application/json")) {
            throw new Error("Static response is not JSON");
          }
          return res.json();
        })
        .then(data => {
          allQuestions = normalizeQuestions(data);
        })
        .catch(err2 => console.error("Error loading static questions.json:", err2));
    });

  fetch('api/discursivas')
    .then(res => {
      if (!res.ok) throw new Error("Flask API not available");
      const contentType = res.headers.get("content-type");
      if (!contentType || !contentType.includes("application/json")) {
        throw new Error("Response is not JSON");
      }
      return res.json();
    })
    .then(data => {
      allDiscursivas = data;
    })
    .catch(err => {
      console.log("Using static fallback for discursivas.json");
      fetch('discursivas.json')
        .then(res => {
          if (!res.ok) throw new Error("Static file discursivas.json not found");
          const contentType = res.headers.get("content-type");
          if (!contentType || !contentType.includes("application/json")) {
            throw new Error("Static response is not JSON");
          }
          return res.json();
        })
        .then(data => {
          allDiscursivas = data;
          if (currentQuizType === 'disc') {
            startDiscursiva(discursivaCategory);
          }
        })
        .catch(err2 => console.error("Error loading static discursivas.json:", err2));
    });
}

// Start simulated exam for a specific category ('ti' or 'general')
// Global configuration options for quiz
let quizSize = '10'; // Default size
let quizOrder = 'random'; // Default order
// 'padrao' = padrão Cesgranrio (reais da banca primeiro, depois inéditas no estilo dela, depois outras bancas);
// 'cesgranrio' = só questões reais da banca; 'todas' = todas as bancas, sem prioridade
let quizBanca = 'padrao';
let quizModo = 'estudo'; // 'estudo' (gabarito a cada questão) ou 'prova' (cronometrado, gabarito no final)

// Tempo médio por questão no modo prova. Referência real da Cesgranrio: BNDES 2024, 70 questões
// em 4 horas (cerca de 3,4 min por questão, marcação do cartão incluída). Ajustar quando o edital
// da SEFAZ-BA informar número de questões e duração das provas.
const MINUTOS_POR_QUESTAO_PROVA = 3.4;
let provaRespostas = [];
let provaTimerId = null;
let provaFimEm = 0;

function provaEmAndamento() {
  return provaTimerId !== null;
}

// Evita perder uma prova cronometrada em andamento por um clique em outro botão
function confirmarAbandonoProva() {
  if (!provaEmAndamento()) return true;
  if (!confirm("Há uma prova cronometrada em andamento. Deseja abandoná-la? As respostas serão perdidas.")) return false;
  pararCronometroProva();
  return true;
}

function minutosDaProva(qtd) {
  return Math.round(qtd * MINUTOS_POR_QUESTAO_PROVA);
}

// Só questões reais da banca (campo banca). Inéditas "no estilo Cesgranrio" citam a banca na fonte,
// mas não podem entrar neste filtro.
function isCesgranrio(q) {
  return String(q.banca || "").toUpperCase() === "CESGRANRIO";
}

// Inédita elaborada no estilo da banca: cita "estilo Cesgranrio" na fonte e não tem o campo banca
function isIneditaEstiloCesgranrio(q) {
  return !q.banca && /estilo cesgranrio/i.test(String(q.source || ""));
}

// Banca de origem para o relatório e para o selo da questão
function bancaDeOrigem(q) {
  if (isCesgranrio(q)) return "Cesgranrio";
  if (isIneditaEstiloCesgranrio(q)) return "Inédita (estilo Cesgranrio)";
  if (q.banca) return String(q.banca).toUpperCase();
  const fonte = String(q.source || "").toUpperCase();
  const conhecida = ["FGV", "FCC", "CEBRASPE", "CESPE", "VUNESP"].find(b => fonte.startsWith(b) || fonte.includes(b + " "));
  if (conhecida) return conhecida === "CESPE" ? "CEBRASPE" : conhecida;
  if (fonte.startsWith("INÉDITA") || fonte.startsWith("INEDITA")) return "Inédita";
  return "Outras";
}

// Prioridade no padrão Cesgranrio: 0 = real da banca, 1 = inédita no estilo dela, 2 = demais bancas
function prioridadeCesgranrio(q) {
  if (isCesgranrio(q)) return 0;
  if (isIneditaEstiloCesgranrio(q)) return 1;
  return 2;
}

function temCincoAlternativas(q) {
  return Object.keys(q.options || {}).length >= 5;
}

// Simulado da SEFAZ-BA (banca Cesgranrio): só múltipla escolha de cinco alternativas.
// Os itens Certo/Errado (Cebraspe) ficam na página "Treino Certo/Errado".
function questoesDoSimulado(category) {
  let base = questionsForCargo(category).filter(temCincoAlternativas);
  if (quizBanca === 'cesgranrio') base = base.filter(isCesgranrio);
  return base;
}

function pararCronometroProva() {
  if (provaTimerId) clearInterval(provaTimerId);
  provaTimerId = null;
}

function atualizarCronometroProva() {
  const el = document.getElementById("prova-cronometro");
  const restante = Math.max(0, provaFimEm - Date.now());
  if (el) {
    const min = Math.floor(restante / 60000);
    const seg = Math.floor((restante % 60000) / 1000);
    el.textContent = `${String(min).padStart(2, "0")}:${String(seg).padStart(2, "0")}`;
    el.classList.toggle("tempo-critico", restante < 5 * 60000);
  }
  if (restante === 0) {
    pararCronometroProva();
    showQuizSummary(true);
  }
}

// Start simulated exam for a specific category ('ti' or 'general')
function startSimulado(category) {
  if (!confirmarAbandonoProva()) return;
  quizCategory = category;

  // Update sub-tab buttons style
  const btnTi = document.getElementById("btn-simulado-ti");
  const btnBrother = document.getElementById("btn-simulado-brother");
  if (category === 'ti') {
    btnTi.classList.add("active");
    btnBrother.classList.remove("active");
  } else {
    btnTi.classList.remove("active");
    btnBrother.classList.add("active");
  }

  // Filter base questions:
  // - If category is 'ti', include both 'ti' (P2) and 'general' (P1) questions!
  // - If category is 'general', include only 'general' questions.
  activeQuizQuestions = questoesDoSimulado(category);

  // Render setup configuration screen
  renderQuizSetup();
}

// Render the quiz configuration setup screen
function renderQuizSetup() {
  const container = document.getElementById("quiz-card");
  const isBrother = quizCategory === 'brother' || quizCategory === 'general';
  const cargoName = quizCategory === 'ti' ? "Auditor Fiscal (TI)" : "Agente de Tributos";
  const numAvailable = activeQuizQuestions.length;
  const numCesgranrio = questionsForCargo(quizCategory).filter(isCesgranrio).length;
  const numCertoErrado = questionsForCargo(quizCategory).filter(q => Object.keys(q.options || {}).length === 2).length;
  const qtdProva = quizSize === 'all' ? numAvailable : Math.min(parseInt(quizSize, 10), numAvailable);
  const descBanca = {
    padrao: `Primeiro as questões reais da Cesgranrio (${numCesgranrio}); se o simulado pedir mais, completa com inéditas no estilo da banca e, por fim, com questões de cinco alternativas de outras bancas, sinalizadas como treino de conteúdo.`,
    cesgranrio: "Somente questões reais da Cesgranrio, com gabarito oficial definitivo.",
    todas: "Todas as questões de cinco alternativas do banco, sem prioridade por banca."
  }[quizBanca];

  container.innerHTML = `
    <div class="quiz-setup-card ${isBrother ? 'setup-brother' : ''}">
      <div class="setup-header">
        <i class="fa-solid fa-sliders setup-icon"></i>
        <h3>Configurar Simulado: ${cargoName}</h3>
      </div>
      <p class="setup-desc">
        ${quizCategory === 'ti' 
          ? "Este simulado mescla <strong>Conhecimentos Gerais (P1)</strong> e <strong>Específicos de TI (P2)</strong> para simular o edital completo." 
          : "Este simulado foca nas disciplinas de <strong>Conhecimentos Gerais e Específicos</strong> comuns ao cargo."}
        <br>Questões de cinco alternativas disponíveis: <strong>${numAvailable}</strong>. A banca da SEFAZ-BA é a Cesgranrio, que usa só múltipla escolha; os ${numCertoErrado} itens Certo/Errado deste cargo ficam na página <strong>Treino Certo/Errado</strong>.
      </p>

      <div class="setup-section">
        <label><i class="fa-solid fa-building-columns"></i> Banca de Origem:</label>
        <div class="setup-options">
          <button class="setup-opt-btn ${quizBanca === 'padrao' ? 'active' : ''}" onclick="selectQuizBanca('padrao')">Padrão Cesgranrio (reais primeiro)</button>
          <button class="setup-opt-btn ${quizBanca === 'cesgranrio' ? 'active' : ''}" onclick="selectQuizBanca('cesgranrio')" ${numCesgranrio === 0 ? 'disabled title="Questões reais da Cesgranrio ainda não importadas"' : ''}>Somente Cesgranrio (${numCesgranrio})</button>
          <button class="setup-opt-btn ${quizBanca === 'todas' ? 'active' : ''}" onclick="selectQuizBanca('todas')">Todas as bancas</button>
        </div>
        <p class="setup-nota">${descBanca} As alternativas aparecem na ordem original da prova, como a banca as organiza.</p>
      </div>

      <div class="setup-section">
        <label><i class="fa-solid fa-stopwatch"></i> Modo:</label>
        <div class="setup-options">
          <button class="setup-opt-btn ${quizModo === 'estudo' ? 'active' : ''}" onclick="selectQuizModo('estudo')">Estudo (gabarito a cada questão)</button>
          <button class="setup-opt-btn ${quizModo === 'prova' ? 'active' : ''}" onclick="selectQuizModo('prova')">Prova cronometrada (gabarito no final)</button>
        </div>
        ${quizModo === 'prova' ? `<p class="setup-nota">Tempo: ${minutosDaProva(qtdProva)} minutos (cerca de 3,4 min por questão, ritmo da Cesgranrio no BNDES 2024: 70 questões em 4 horas; ajustar quando sair o edital da SEFAZ-BA). Sem desconto por erro neste simulado; conferir no edital se haverá.</p>` : ''}
      </div>

      <div class="setup-section">
        <label><i class="fa-solid fa-list-ol"></i> Quantidade de Questões:</label>
        <div class="setup-options">
          <button class="setup-opt-btn ${quizSize === '10' ? 'active' : ''}" onclick="selectQuizSize('10')">10 Questões</button>
          <button class="setup-opt-btn ${quizSize === '20' ? 'active' : ''}" onclick="selectQuizSize('20')">20 Questões</button>
          <button class="setup-opt-btn ${quizSize === '40' ? 'active' : ''}" onclick="selectQuizSize('40')">40 Questões</button>
          <button class="setup-opt-btn ${quizSize === 'all' ? 'active' : ''}" onclick="selectQuizSize('all')">Todas (${numAvailable})</button>
        </div>
      </div>

      <div class="setup-section">
        <label><i class="fa-solid fa-shuffle"></i> Ordem das Questões:</label>
        <div class="setup-options">
          <button class="setup-opt-btn ${quizOrder === 'random' ? 'active' : ''}" onclick="selectQuizOrder('random')">Aleatória (Embaralhar)</button>
          <button class="setup-opt-btn ${quizOrder === 'sequence' ? 'active' : ''}" onclick="selectQuizOrder('sequence')">Padrão do Banco</button>
        </div>
      </div>

      <button class="start-quiz-btn" onclick="launchSimuladoWithConfig()">
        <i class="fa-solid fa-play"></i> Iniciar Simulado
      </button>
    </div>
  `;
}

// Select size configuration
function selectQuizSize(size) {
  quizSize = size;
  renderQuizSetup();
}

// Select order configuration
function selectQuizOrder(order) {
  quizOrder = order;
  renderQuizSetup();
}

function selectQuizBanca(banca) {
  quizBanca = banca;
  activeQuizQuestions = questoesDoSimulado(quizCategory);
  renderQuizSetup();
}

function selectQuizModo(modo) {
  quizModo = modo;
  activeQuizQuestions = questoesDoSimulado(quizCategory);
  renderQuizSetup();
}

// Launch the quiz with current configurations
function launchSimuladoWithConfig() {
  // Alternativas na ordem original: no padrão Cesgranrio a ordem é traço da banca
  const baseQuestions = questoesDoSimulado(quizCategory).slice();

  // Handle Order
  if (quizOrder === 'random') {
    // Fisher-Yates Shuffle
    for (let i = baseQuestions.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [baseQuestions[i], baseQuestions[j]] = [baseQuestions[j], baseQuestions[i]];
    }
  }

  // Padrão Cesgranrio: reais da banca primeiro (ordenação estável preserva a ordem sorteada acima)
  if (quizBanca === 'padrao') {
    baseQuestions.sort((a, b) => prioridadeCesgranrio(a) - prioridadeCesgranrio(b));
  }

  // Handle Size
  if (quizSize !== 'all') {
    const sizeNum = parseInt(quizSize, 10);
    activeQuizQuestions = baseQuestions.slice(0, sizeNum);
  } else {
    activeQuizQuestions = baseQuestions;
  }

  // Reset quiz state
  currentQuestionIdx = 0;
  selectedOption = null;
  answerChecked = false;
  score.correct = 0;
  score.total = activeQuizQuestions.length;
  provaRespostas = [];

  pararCronometroProva();
  if (quizModo === 'prova' && activeQuizQuestions.length > 0) {
    provaFimEm = Date.now() + minutosDaProva(activeQuizQuestions.length) * 60000;
    provaTimerId = setInterval(atualizarCronometroProva, 1000);
  }

  renderQuestion();
}


// Inicia um simulado apenas com as questões vencidas na fila de revisão espaçada (gamificação)
function startRevisaoEspacada() {
  if (typeof gamifIdsParaRevisarHoje !== "function" || !Array.isArray(allQuestions)) return;

  const idsHoje = gamifIdsParaRevisarHoje();
  if (idsHoje.length === 0) {
    if (typeof gamifMostrarToast === "function") gamifMostrarToast("Nenhuma questão pendente de revisão hoje.", "fa-circle-check");
    return;
  }

  if (!confirmarAbandonoProva()) return;
  const questoesRevisao = allQuestions.filter(q => idsHoje.includes(q.id)).map(shuffleOptions);

  document.querySelectorAll(".trilha-selector-btn[id^='btn-simulado-']").forEach(btn => btn.classList.remove("active"));
  switchQuizType('mc');

  // A revisão roda sempre com gabarito imediato, sem alterar o modo escolhido pelo usuário
  quizCategory = 'revisao';
  activeQuizQuestions = questoesRevisao;
  currentQuestionIdx = 0;
  selectedOption = null;
  answerChecked = false;
  score.correct = 0;
  score.total = activeQuizQuestions.length;

  const simuladosTab = document.querySelector('[data-tab="simulados"]');
  if (simuladosTab) simuladosTab.click();

  renderQuestion();
}

// Render the current question card
function renderQuestion() {
  const container = document.getElementById("quiz-card");
  
  if (activeQuizQuestions.length === 0) {
    container.innerHTML = `
      <div class="empty-state">
        <i class="fa-solid fa-triangle-exclamation text-cyan"></i> Nenhuma questão cadastrada para este simulado ainda.
      </div>
    `;
    return;
  }

  if (currentQuestionIdx >= activeQuizQuestions.length) {
    showQuizSummary();
    return;
  }

  const q = activeQuizQuestions[currentQuestionIdx];
  const emProva = quizModo === 'prova' && provaTimerId !== null;
  const ultima = currentQuestionIdx + 1 >= activeQuizQuestions.length;

  // Generate options list
  let optionsHtml = '';
  for (const [key, val] of Object.entries(q.options)) {
    const isSelected = selectedOption === key;
    optionsHtml += `
      <div class="quiz-option ${isSelected ? 'selected' : ''} ${quizCategory === 'brother' || quizCategory === 'general' ? 'option-brother' : ''}" 
           id="opt-${key}" 
           onclick="selectQuizOption('${key}')">
        <div class="option-letter">${key}</div>
        <div class="option-text">${escapeHtml(val)}</div>
      </div>
    `;
  }

  container.innerHTML = `
    <div class="quiz-meta-info">
      <span class="quiz-badge badge-subject">${q.subject}</span>
      <span class="quiz-badge badge-source">${q.source}</span>
      <span class="quiz-badge badge-source">Questão ${currentQuestionIdx + 1} de ${activeQuizQuestions.length}</span>
      ${quizCategory !== 'revisao' && !isCesgranrio(q) ? `<span class="quiz-badge badge-source" title="Questão de outra banca, usada para treinar o conteúdo">Treino de conteúdo: ${escapeHtml(bancaDeOrigem(q))}</span>` : ''}
      ${emProva ? `<span class="quiz-badge badge-cronometro"><i class="fa-solid fa-stopwatch" aria-hidden="true"></i> <span id="prova-cronometro" role="timer" aria-label="Tempo restante da prova">--:--</span></span>` : ''}
    </div>
    
    <div class="quiz-question-text">
      ${escapeHtml(q.question)}
    </div>
    
    <div class="quiz-options-list">
      ${optionsHtml}
    </div>

    <!-- Explanation slide-down box -->
    <div class="quiz-explanation-box" id="explanation-box">
      <div class="explanation-title" id="explanation-title"></div>
      <div class="explanation-text" id="explanation-text"></div>
    </div>
    
    <div class="quiz-actions">
      ${emProva
        ? `<button class="btn btn-secondary" onclick="confirmarRespostaProva(true)">Deixar em branco</button>
           <button class="btn" id="quiz-action-btn" onclick="confirmarRespostaProva(false)" disabled>${ultima ? 'Entregar Prova' : 'Confirmar e Avançar'}</button>`
        : `<span class="text-muted" style="font-size: 13px;">Acertos: ${score.correct}/${currentQuestionIdx}</span>
           <button class="btn" id="quiz-action-btn" onclick="checkQuizAnswer()" disabled>Verificar Resposta</button>`}
    </div>
  `;
  if (emProva) atualizarCronometroProva();
}

// Modo prova: registra a resposta sem revelar o gabarito e segue para a próxima questão
function confirmarRespostaProva(emBranco) {
  if (!emBranco && !selectedOption) return;
  const q = activeQuizQuestions[currentQuestionIdx];
  const marcada = emBranco ? null : selectedOption;
  const acertou = marcada === q.correct;
  provaRespostas.push({ q, marcada, acertou });
  if (acertou) score.correct++;
  if (marcada && typeof gamifOnQuizAnswer === "function") {
    gamifOnQuizAnswer(q.id, q.subject, acertou);
    gamifProcessarEventosPendentes();
  }
  if (currentQuestionIdx + 1 >= activeQuizQuestions.length) {
    pararCronometroProva();
    showQuizSummary(false);
    return;
  }
  nextQuizQuestion();
}

// Select option handler
function selectQuizOption(optionKey) {
  if (answerChecked) return; // Cannot change answer after submission

  selectedOption = optionKey;
  
  // Remove selected class from all options
  document.querySelectorAll(".quiz-option").forEach(opt => opt.classList.remove("selected"));
  
  // Add selected class to current option
  const optCard = document.getElementById(`opt-${optionKey}`);
  if (optCard) optCard.classList.add("selected");

  // Enable button
  const actionBtn = document.getElementById("quiz-action-btn");
  if (actionBtn) actionBtn.removeAttribute("disabled");
}

// Check if answer is correct and reveal explanation
function checkQuizAnswer() {
  const actionBtn = document.getElementById("quiz-action-btn");
  if (actionBtn && (actionBtn.textContent.trim() === "Próxima Questão" || actionBtn.textContent.trim() === "Finalizar Simulado")) {
    nextQuizQuestion();
    return;
  }

  if (!selectedOption || answerChecked) return;

  answerChecked = true;
  const q = activeQuizQuestions[currentQuestionIdx];
  const isCorrect = selectedOption === q.correct;
  
  // Highlights
  const correctCard = document.getElementById(`opt-${q.correct}`);
  if (correctCard) {
    correctCard.classList.remove("selected");
    correctCard.classList.add("correct-answer");
  }

  if (!isCorrect) {
    const wrongCard = document.getElementById(`opt-${selectedOption}`);
    if (wrongCard) {
      wrongCard.classList.remove("selected");
      wrongCard.classList.add("wrong-answer");
    }
  } else {
    score.correct++;
  }

  if (typeof gamifOnQuizAnswer === "function") {
    gamifOnQuizAnswer(q.id, q.subject, isCorrect);
    gamifProcessarEventosPendentes();
  }

  // Render explanation box
  const expBox = document.getElementById("explanation-box");
  const expTitle = document.getElementById("explanation-title");
  const expText = document.getElementById("explanation-text");

  if (isCorrect) {
    expBox.className = "quiz-explanation-box correct";
    expTitle.innerHTML = `<i class="fa-solid fa-circle-check text-correct"></i> Resposta Correta!`;
    expTitle.className = "explanation-title text-correct";
  } else {
    expBox.className = "quiz-explanation-box wrong";
    expTitle.innerHTML = `<i class="fa-solid fa-circle-xmark text-wrong"></i> Resposta Incorreta (Gabarito: ${q.correct})`;
    expTitle.className = "explanation-title text-wrong";
  }

  if (q.option_explanations) {
    let breakdownHtml = `
      <div class="option-breakdown-title" style="margin-top: 14px; margin-bottom: 10px; font-weight: 600; font-size: 13.5px; color: #fff;">
        Justificativa de cada alternativa:
      </div>
      <div class="option-breakdown-list" style="display: flex; flex-direction: column; gap: 8px;">
    `;
    
    for (const [key, val] of Object.entries(q.option_explanations)) {
      const isOptionCorrect = key === q.correct;
      const isSelectedOption = key === selectedOption;
      
      let icon = isOptionCorrect 
        ? 'fa-circle-check text-correct' 
        : 'fa-circle-xmark text-wrong';
        
      let itemBg = isOptionCorrect 
        ? 'rgba(16, 185, 129, 0.04)' 
        : (isSelectedOption ? 'rgba(239, 68, 68, 0.04)' : 'rgba(255, 255, 255, 0.01)');
        
      let itemBorder = isOptionCorrect 
        ? 'rgba(16, 185, 129, 0.15)' 
        : (isSelectedOption ? 'rgba(239, 68, 68, 0.15)' : 'var(--border-color)');
        
      breakdownHtml += `
        <div class="option-breakdown-item" style="background-color: ${itemBg}; border: 1px solid ${itemBorder}; padding: 10px 14px; border-radius: 6px; display: flex; align-items: flex-start; gap: 10px; font-size: 13px; line-height: 1.5;">
          <i class="fa-solid ${icon}" style="margin-top: 3px; font-size: 14px;"></i>
          <div>
            <strong style="color: #fff; margin-right: 4px;">Alternativa ${key}:</strong>
            <span style="color: var(--text-muted);">${escapeHtml(val)}</span>
          </div>
        </div>
      `;
    }
    
    breakdownHtml += `
      </div>
      <div style="margin-top: 16px; padding-top: 12px; border-top: 1px solid rgba(255,255,255,0.06); font-size: 13px; color: var(--text-muted); line-height: 1.5;">
        <strong>Resumo da Questão:</strong> ${escapeHtml(q.explanation)}
      </div>
    `;
    
    expText.innerHTML = breakdownHtml;
  } else {
    expText.textContent = q.explanation;
  }
  
  expBox.style.display = "block";

  // Toggle button text
  if (currentQuestionIdx + 1 >= activeQuizQuestions.length) {
    actionBtn.textContent = "Finalizar Simulado";
  } else {
    actionBtn.textContent = "Próxima Questão";
  }
}

// Proceed to next question
function nextQuizQuestion() {
  currentQuestionIdx++;
  selectedOption = null;
  answerChecked = false;
  renderQuestion();
}

// Render final score summary card
function showQuizSummary(tempoEsgotado) {
  pararCronometroProva();
  const container = document.getElementById("quiz-card");
  if (quizModo === 'prova' && quizCategory !== 'revisao') {
    renderResumoProva(container, tempoEsgotado === true);
    return;
  }
  const pct = Math.round((score.correct / score.total) * 100) || 0;
  
  let resultIcon = "fa-trophy text-cyan";
  let resultTitle = "Excelente resultado!";
  let resultDesc = `Vocês acertaram ${score.correct} de ${score.total} questões (${pct}%). Continuem nesse ritmo!`;

  if (pct < 50) {
    resultIcon = "fa-circle-exclamation text-purple";
    resultTitle = "Precisamos revisar!";
    resultDesc = `Vocês acertaram ${score.correct} de ${score.total} questões (${pct}%). Revisem a teoria nas abas de trilha e tentem novamente!`;
  }

  container.innerHTML = `
    <div class="quiz-score-summary">
      <i class="fa-solid ${resultIcon}"></i>
      <h4>${resultTitle}</h4>
      <p>${resultDesc}</p>
      <button class="btn btn-secondary" onclick="startSimulado('${quizCategory}')">
        <i class="fa-solid fa-rotate-left"></i> Refazer Simulado
      </button>
    </div>
  `;
}

// Resultado do modo prova: nota geral, desempenho por disciplina e gabarito comentado
function renderResumoProva(container, tempoEsgotado) {
  const total = activeQuizQuestions.length;
  const marcadas = provaRespostas.filter(r => r.marcada).length;
  const pct = Math.round((score.correct / total) * 100) || 0;

  const porDisciplina = {};
  provaRespostas.forEach(r => {
    const d = porDisciplina[r.q.subject] || (porDisciplina[r.q.subject] = { acertos: 0, total: 0 });
    d.total++;
    if (r.acertou) d.acertos++;
  });
  const linhasDisciplina = Object.entries(porDisciplina)
    .sort((a, b) => (a[1].acertos / a[1].total) - (b[1].acertos / b[1].total))
    .map(([nome, d]) => {
      const p = Math.round((d.acertos / d.total) * 100);
      return `<li><span>${escapeHtml(nome)}</span><strong>${d.acertos}/${d.total} (${p}%)</strong></li>`;
    }).join("");

  // Desempenho por banca de origem (Cesgranrio real x inéditas x outras bancas)
  const porBanca = {};
  provaRespostas.forEach(r => {
    const b = bancaDeOrigem(r.q);
    const d = porBanca[b] || (porBanca[b] = { acertos: 0, total: 0 });
    d.total++;
    if (r.acertou) d.acertos++;
  });
  const linhasBanca = Object.entries(porBanca)
    .sort((a, b) => b[1].total - a[1].total)
    .map(([nome, d]) => `<li><span>${escapeHtml(nome)}</span><strong>${d.acertos}/${d.total} (${Math.round((d.acertos / d.total) * 100)}%)</strong></li>`)
    .join("");

  // Distribuição das letras corretas neste simulado (o perfil da banca mostra letras equilibradas por seção)
  const letras = { A: 0, B: 0, C: 0, D: 0, E: 0 };
  activeQuizQuestions.forEach(q => { if (q.correct in letras) letras[q.correct]++; });
  const linhaLetras = Object.entries(letras).map(([l, n]) => `<li><span>${l}</span><strong>${n}</strong></li>`).join("");

  // Para cada questão: alternativa marcada e correta (com texto) e a justificativa da marcada, quando houver
  const gabarito = provaRespostas.map((r, i) => {
    const justificativas = r.q.option_explanations || {};
    const linhaMarcada = r.marcada
      ? `<p><strong>Sua resposta (${r.marcada}):</strong> ${escapeHtml(r.q.options[r.marcada] || "")}</p>
         ${!r.acertou && justificativas[r.marcada] ? `<p class="prova-just">${escapeHtml(justificativas[r.marcada])}</p>` : ""}`
      : `<p><strong>Sua resposta:</strong> em branco</p>`;
    return `
    <details class="prova-item ${r.acertou ? 'acerto' : 'erro'}">
      <summary>
        <span class="status-indicator-dot ${r.acertou ? 'dot-green' : 'dot-red'}" aria-hidden="true"></span>
        Questão ${i + 1}: ${escapeHtml(r.q.subject)} &middot; ${r.acertou ? 'acerto' : 'erro'}; marcada ${r.marcada || 'em branco'}, gabarito ${r.q.correct}
      </summary>
      <div class="prova-item-corpo">
        <p>${escapeHtml(r.q.question)}</p>
        ${linhaMarcada}
        <p><strong>Gabarito (${r.q.correct}):</strong> ${escapeHtml(r.q.options[r.q.correct] || "")}</p>
        ${justificativas[r.q.correct] ? `<p class="prova-just">${escapeHtml(justificativas[r.q.correct])}</p>` : ""}
        <p><strong>Resumo:</strong> ${escapeHtml(r.q.explanation || "")}</p>
      </div>
    </details>`;
  }).join("");

  container.innerHTML = `
    <div class="quiz-score-summary prova-resumo">
      <i class="fa-solid ${pct >= 50 ? 'fa-trophy text-cyan' : 'fa-circle-exclamation text-purple'}"></i>
      <h4>${tempoEsgotado ? 'Tempo esgotado!' : 'Prova entregue!'}</h4>
      <p>Acertos: <strong>${score.correct} de ${total}</strong> (${pct}%). Marcadas: ${marcadas}; em branco ou não alcançadas: ${total - marcadas}.</p>
      <div class="prova-blocos">
        <div>
          <h5>Desempenho por disciplina (pior primeiro)</h5>
          <ul class="prova-disciplinas">${linhasDisciplina || '<li>Nenhuma questão respondida.</li>'}</ul>
          <h5>Desempenho por banca de origem</h5>
          <ul class="prova-disciplinas prova-bancas">${linhasBanca || '<li>Nenhuma questão respondida.</li>'}</ul>
          <h5>Letras do gabarito neste simulado</h5>
          <ul class="prova-disciplinas prova-letras">${linhaLetras}</ul>
          <p class="setup-nota">Nas provas reais da Cesgranrio, as letras saem equilibradas dentro de cada seção. Chutar a letra que menos apareceu só ajuda como desempate final, dentro da mesma seção; eliminar alternativas rende muito mais.</p>
        </div>
        <div>
          <h5>Gabarito comentado</h5>
          ${gabarito || '<p class="text-muted">Nenhuma questão respondida.</p>'}
        </div>
      </div>
      <button class="btn btn-secondary" onclick="startSimulado('${quizCategory}')">
        <i class="fa-solid fa-rotate-left"></i> Nova Prova
      </button>
    </div>
  `;
}

// ==========================================================================
// TREINO CERTO/ERRADO (itens de duas opções, fora do simulado no padrão Cesgranrio)
// ==========================================================================

const treinoCE = { cargo: 'ti', lista: [], idx: 0, acertos: 0, respondida: false };

function questoesTreinoCE(cargo) {
  return questionsForCargo(cargo).filter(q => Object.keys(q.options || {}).length === 2);
}

function iniciarTreinoCE(cargo) {
  treinoCE.cargo = cargo;
  const lista = questoesTreinoCE(cargo).slice();
  for (let i = lista.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [lista[i], lista[j]] = [lista[j], lista[i]];
  }
  treinoCE.lista = lista;
  treinoCE.idx = 0;
  treinoCE.acertos = 0;
  treinoCE.respondida = false;
  ["ti", "general"].forEach(c => {
    const btn = document.getElementById(`btn-treino-ce-${c}`);
    if (btn) btn.classList.toggle("active", c === cargo);
  });
  renderTreinoCE();
}

function renderTreinoCE() {
  const container = document.getElementById("treino-ce-card");
  if (!container) return;
  const lista = treinoCE.lista;
  if (lista.length === 0) {
    container.innerHTML = `<div class="empty-state"><i class="fa-solid fa-triangle-exclamation text-cyan"></i> Nenhum item Certo/Errado cadastrado para este cargo.</div>`;
    return;
  }
  if (treinoCE.idx >= lista.length) {
    const pct = Math.round((treinoCE.acertos / lista.length) * 100);
    container.innerHTML = `
      <div class="quiz-score-summary">
        <i class="fa-solid ${pct >= 50 ? 'fa-trophy text-cyan' : 'fa-circle-exclamation text-purple'}"></i>
        <h4>Treino concluído</h4>
        <p>Acertos: <strong>${treinoCE.acertos} de ${lista.length}</strong> (${pct}%).</p>
        <button class="btn btn-secondary" onclick="iniciarTreinoCE('${treinoCE.cargo}')"><i class="fa-solid fa-rotate-left"></i> Recomeçar em outra ordem</button>
      </div>`;
    return;
  }
  const q = lista[treinoCE.idx];
  container.innerHTML = `
    <div class="quiz-meta-info">
      <span class="quiz-badge badge-subject">${escapeHtml(q.subject || "")}</span>
      <span class="quiz-badge badge-source">${escapeHtml(q.source || "")}</span>
      <span class="quiz-badge badge-source">Item ${treinoCE.idx + 1} de ${lista.length}</span>
    </div>
    <div class="quiz-question-text">${escapeHtml(q.question)}</div>
    <div class="quiz-options-list" role="group" aria-label="Julgue o item">
      <button type="button" class="quiz-option" id="treino-opt-C" onclick="responderTreinoCE('C')"><span class="option-letter">C</span><span class="option-text">Certo</span></button>
      <button type="button" class="quiz-option" id="treino-opt-E" onclick="responderTreinoCE('E')"><span class="option-letter">E</span><span class="option-text">Errado</span></button>
    </div>
    <div class="quiz-explanation-box" id="treino-ce-explicacao" aria-live="polite">
      <div class="explanation-title" id="treino-ce-titulo"></div>
      <div class="explanation-text" id="treino-ce-texto"></div>
    </div>
    <div class="quiz-actions">
      <span class="text-muted" style="font-size: 13px;">Acertos: ${treinoCE.acertos}/${treinoCE.idx}</span>
      <button class="btn" id="treino-ce-proximo" onclick="proximoTreinoCE()" disabled>Próximo item</button>
    </div>`;
}

function responderTreinoCE(letra) {
  if (treinoCE.respondida) return;
  treinoCE.respondida = true;
  const q = treinoCE.lista[treinoCE.idx];
  const acertou = letra === q.correct;
  if (acertou) treinoCE.acertos++;
  const certo = document.getElementById(`treino-opt-${q.correct}`);
  if (certo) certo.classList.add("correct-answer");
  if (!acertou) {
    const marcado = document.getElementById(`treino-opt-${letra}`);
    if (marcado) marcado.classList.add("wrong-answer");
  }
  const box = document.getElementById("treino-ce-explicacao");
  const titulo = document.getElementById("treino-ce-titulo");
  const gabarito = q.correct === 'C' ? 'Certo' : 'Errado';
  box.className = `quiz-explanation-box ${acertou ? 'correct' : 'wrong'}`;
  titulo.className = `explanation-title ${acertou ? 'text-correct' : 'text-wrong'}`;
  titulo.innerHTML = acertou
    ? `<i class="fa-solid fa-circle-check text-correct"></i> Você acertou: o item está ${gabarito.toLowerCase()}.`
    : `<i class="fa-solid fa-circle-xmark text-wrong"></i> Gabarito: ${gabarito}`;
  document.getElementById("treino-ce-texto").innerHTML = escapeHtml(q.explanation || "");
  box.style.display = "block";
  const btn = document.getElementById("treino-ce-proximo");
  btn.removeAttribute("disabled");
  btn.textContent = treinoCE.idx + 1 >= treinoCE.lista.length ? "Ver resultado" : "Próximo item";
  if (typeof gamifOnQuizAnswer === "function") {
    gamifOnQuizAnswer(q.id, q.subject, acertou);
    if (typeof gamifProcessarEventosPendentes === "function") gamifProcessarEventosPendentes();
  }
}

function proximoTreinoCE() {
  if (!treinoCE.respondida) return;
  treinoCE.idx++;
  treinoCE.respondida = false;
  renderTreinoCE();
}

// ==========================================================================
// DISCURSIVA LOGIC
// ==========================================================================

let allDiscursivas = [];
let activeDiscursiva = null;
let activeDiscursivaList = [];
let currentDiscursivaIdx = 0;
let discursivaCategory = 'ti';
let discursivaAnswerChecked = false;
let currentQuizType = 'mc'; // 'mc' = Multiple Choice, 'disc' = Discursiva

// Switch between Multiple Choice and Discursiva
function switchQuizType(type) {
  currentQuizType = type;
  const btnMc = document.getElementById("btn-quiz-mc");
  const btnDisc = document.getElementById("btn-quiz-disc");
  const mcContainer = document.getElementById("mc-container");
  const discContainer = document.getElementById("discursiva-container");

  if (type === 'mc') {
    btnMc.classList.add("active");
    btnDisc.classList.remove("active");
    mcContainer.style.display = "block";
    discContainer.style.display = "none";
    
    // Reset buttons styles to normal ciano/borderless
    btnMc.style.backgroundColor = "rgba(6, 182, 212, 0.08)";
    btnMc.style.borderColor = "rgba(6, 182, 212, 0.15)";
    btnDisc.style.backgroundColor = "transparent";
    btnDisc.style.borderColor = "transparent";

    // Prova cronometrada em andamento continua de onde parou (o tempo seguiu correndo, como na prova real)
    if (!provaEmAndamento()) startSimulado(quizCategory);
  } else {
    btnMc.classList.remove("active");
    btnDisc.classList.add("active");
    
    // Change style on active class for discursivas (purple)
    btnDisc.style.backgroundColor = "rgba(139, 92, 246, 0.08)";
    btnDisc.style.borderColor = "rgba(139, 92, 246, 0.15)";
    btnMc.style.backgroundColor = "transparent";
    btnMc.style.borderColor = "transparent";
    
    mcContainer.style.display = "none";
    discContainer.style.display = "block";
    startDiscursiva(discursivaCategory);
  }
}

// Start discursiva study
function startDiscursiva(category) {
  discursivaCategory = category;
  
  const btnTi = document.getElementById("btn-discursiva-ti");
  const btnBrother = document.getElementById("btn-discursiva-brother");
  
  if (category === 'ti') {
    btnTi.classList.add("active");
    btnBrother.classList.remove("active");
  } else {
    btnTi.classList.remove("active");
    btnBrother.classList.add("active");
  }

  // Discursivas reais da Cesgranrio (banca da SEFAZ-BA) primeiro; ordenação estável mantém o resto
  activeDiscursivaList = allDiscursivas.filter(d => d.category === category)
    .sort((a, b) => (isCesgranrio(b) ? 1 : 0) - (isCesgranrio(a) ? 1 : 0));
  currentDiscursivaIdx = 0;
  
  if (activeDiscursivaList.length > 0) {
    activeDiscursiva = activeDiscursivaList[currentDiscursivaIdx];
  } else {
    activeDiscursiva = null;
  }
  
  discursivaAnswerChecked = false;
  renderDiscursiva();
}

// Aceita os três formatos de discursiva do banco: o original (context, question, criteria {item1, item2},
// sample_answer), o da SEFAZ-CE 2021 (enunciado, padrao_resposta, criterios_avaliacao [{criterio, pontos}])
// e o da Cesgranrio (criteria com rótulos livres, formato, pontuacao, padrao_oficial).
function normalizarDiscursiva(d) {
  let criterios = [];
  if (d.criteria && typeof d.criteria === "object") {
    criterios = Object.entries(d.criteria).map(([k, v]) => ({
      rotulo: /^item\d+$/i.test(k) ? `Item ${k.replace(/\D/g, "")}` : k,
      texto: String(v)
    }));
  } else if (Array.isArray(d.criterios_avaliacao)) {
    criterios = d.criterios_avaliacao.map((c, i) => ({
      rotulo: `Critério ${i + 1}${c.pontos !== undefined ? ` (${String(c.pontos).replace(".", ",")} pontos)` : ""}`,
      texto: String(c.criterio || "")
    }));
  }
  return {
    subject: d.subject || "",
    banca: d.banca || "",
    source: d.source || (d.certame ? `${d.banca} - ${d.certame}` : ""),
    title: d.title || "",
    context: d.context || "",
    question: d.question || d.enunciado || "",
    sample_answer: d.sample_answer || d.padrao_resposta || "",
    criterios,
    formato: d.formato || "",
    pontuacao: d.pontuacao || "",
    nota_formato: d.nota_formato || "",
    padrao_oficial: d.padrao_oficial === true
  };
}

// Render discursiva card
function renderDiscursiva() {
  const container = document.getElementById("discursiva-card");
  
  if (!activeDiscursiva) {
    container.innerHTML = `
      <div class="empty-state">
        <i class="fa-solid fa-triangle-exclamation text-cyan"></i> Nenhuma questão discursiva cadastrada para esta trilha ainda.
      </div>
    `;
    return;
  }

  const d = normalizarDiscursiva(activeDiscursiva);
  const criteriosHtml = d.criterios.length
    ? d.criterios.map(c => `<div class="criteria-item"><strong>${escapeHtml(c.rotulo)}:</strong> ${escapeHtml(c.texto)}</div>`).join("")
    : `<div class="criteria-item">Sem critérios detalhados para esta questão.</div>`;

  container.innerHTML = `
    <div class="quiz-meta-info">
      <span class="quiz-badge badge-subject">${escapeHtml(d.subject)}</span>
      <span class="quiz-badge badge-source">Banca: ${escapeHtml(d.banca)}</span>
      ${d.source ? `<span class="quiz-badge badge-source">${escapeHtml(d.source)}</span>` : ''}
      <span class="quiz-badge badge-source">Discursiva ${currentDiscursivaIdx + 1} de ${activeDiscursivaList.length}</span>
    </div>

    <h4 style="color:#fff; font-family:var(--font-display); font-size:16px; margin-bottom:12px;">${escapeHtml(d.title)}</h4>
    ${d.formato || d.pontuacao ? `<p class="setup-nota"><strong>Formato:</strong> ${escapeHtml(d.formato || '')}${d.pontuacao ? ` &middot; <strong>Valor:</strong> ${escapeHtml(d.pontuacao)}` : ''}${d.nota_formato ? `<br>${escapeHtml(d.nota_formato)}` : ''}</p>` : ''}

    ${d.context ? `<div class="discursiva-context-box">
      <strong>Contexto / Caso:</strong><br>
      ${escapeHtml(d.context)}
    </div>` : ''}

    <div class="quiz-question-text" style="font-size:14.5px; background: rgba(var(--accent-cyan-rgb), 0.06); border: 1px solid rgba(var(--accent-cyan-rgb), 0.2); border-radius: 8px; padding: 12px 14px;">
      <strong>Enunciado da Questão:</strong><br>
      ${escapeHtml(d.question)}
    </div>

    <div class="discursiva-input-area">
      <label for="user-discursiva-ans" style="display:block; font-size:12px; color:var(--text-muted); margin-bottom:8px; font-weight:600;">Rascunho de Resposta (opcional):</label>
      <textarea id="user-discursiva-ans" class="discursiva-textarea ${discursivaCategory === 'general' ? 'focus-brother' : ''}" placeholder="Escrevam aqui um rascunho da resposta antes de abrir o espelho de correção..."></textarea>
    </div>

    <!-- Feedback correction criteria & sample answer -->
    <div class="quiz-explanation-box correct" id="discursiva-feedback-box" style="display:none; background-color:rgba(255, 255, 255, 0.02); border-color:var(--border-color);">
      <div class="explanation-title text-cyan" style="color:var(--accent-cyan);"><i class="fa-solid fa-clipboard-check"></i> ${d.padrao_oficial ? 'O que a banca pontua' : 'Critérios de Correção'} (Banca ${escapeHtml(d.banca)})</div>
      <div class="criteria-list">${criteriosHtml}</div>

      <div class="explanation-title text-correct" style="margin-top:20px; color:var(--accent-green);"><i class="fa-solid fa-circle-check"></i> ${d.padrao_oficial ? 'Padrão de resposta oficial da banca' : 'Resposta padrão sugerida'}</div>
      <div class="explanation-text" style="background-color:rgba(16, 185, 129, 0.02); border:1px solid rgba(16, 185, 129, 0.1); padding:16px; border-radius:6px; color:var(--text-main); font-size:13.5px;">${escapeHtml(d.sample_answer)}</div>
    </div>

    <div class="quiz-actions" style="margin-top:20px;">
      <button class="btn btn-secondary" id="discursiva-restart-btn" onclick="restartDiscursivaCurrent()" style="display:none;">
        <i class="fa-solid fa-rotate-left"></i> Limpar Rascunho
      </button>
      <button class="btn" id="discursiva-action-btn" onclick="checkDiscursivaAnswer()">
        Verificar Padrão de Resposta (Espelho)
      </button>
    </div>
  `;
}

// Reveal discursiva correction criteria and sample answer
function checkDiscursivaAnswer() {
  const btn = document.getElementById("discursiva-action-btn");
  const restartBtn = document.getElementById("discursiva-restart-btn");
  const feedbackBox = document.getElementById("discursiva-feedback-box");
  
  if (discursivaAnswerChecked) {
    if (currentDiscursivaIdx + 1 < activeDiscursivaList.length) {
      currentDiscursivaIdx++;
      activeDiscursiva = activeDiscursivaList[currentDiscursivaIdx];
      discursivaAnswerChecked = false;
      renderDiscursiva();
    } else {
      startDiscursiva(discursivaCategory);
    }
    return;
  }

  discursivaAnswerChecked = true;
  feedbackBox.style.display = "block";
  if (restartBtn) restartBtn.style.display = "inline-flex";

  if (currentDiscursivaIdx + 1 < activeDiscursivaList.length) {
    btn.textContent = "Próxima Questão Discursiva";
  } else {
    btn.textContent = "Reiniciar do Início";
    btn.className = "btn btn-secondary";
  }
}

// Restart current discursiva question (clear text)
function restartDiscursivaCurrent() {
  const ta = document.getElementById("user-discursiva-ans");
  if (ta) ta.value = "";
  
  discursivaAnswerChecked = false;
  renderDiscursiva();
}

// Interactive YouTube Video Player Handler
function changeVideo(iframeId, videoId, btn) {
  const iframe = document.getElementById(iframeId);
  if (iframe) {
    iframe.src = `https://www.youtube.com/embed/${videoId}`;
  }
  
  // Update active status inside the playlist
  const playlist = btn.parentElement;
  playlist.querySelectorAll(".playlist-btn").forEach(b => b.classList.remove("active"));
  btn.classList.add("active");
}

// Filter Glossario Cards
function filterGlossario() {
  const input = document.getElementById('glossario-search');
  if (!input) return;
  const filter = input.value.toLowerCase();
  const cards = document.querySelectorAll('.glossario-card');
  
  cards.forEach(card => {
    const text = card.textContent.toLowerCase();
    if (text.includes(filter)) {
      card.style.display = "block";
    } else {
      card.style.display = "none";
    }
  });
}

function clearGlossarioSearch() {
  const input = document.getElementById('glossario-search');
  if (input) {
    input.value = "";
    filterGlossario();
  }
}

