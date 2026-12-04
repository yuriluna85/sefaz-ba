"""Fase E do PLANO_MODO_CESGRANRIO.md: apostila de Gestão e Governança de TI.

1. Correções da releitura de 02/12/2026: APO09 (acordos, e não contratos, de serviço); definição de problema na
   ITIL 4 (causa ou causa potencial, não só causa raiz desconhecida); nome da prática de mudanças; Guia do Scrum 2020
   (autogerenciável, sem "líder-servidor", responsabilidades); folga do caminho crítico (em geral zero, pode ser
   negativa); CMMI V3.0 (2023) e nível 0 de maturidade; documento inicial da IN SGD/ME 94/2022 (DFD, não DOD) e
   Mapa de Gerenciamento de Riscos; PMBOK 8ª edição (novembro de 2025).
2. Acréscimos guiados pelas questões reais da Cesgranrio no banco: BNDES 2024, Desenvolvimento 48 (Nexus), 51 (ROI),
   52 (CAB e RFC) e 67 (qualidade de dados); básicas 7 e 17 (políticas públicas); CNU 2024, bloco 2, 13, 15 e 20
   (governo digital). Seções novas 17 (governança de dados), 18 (governo digital, governança pública e políticas
   públicas) e 19 ("Como a Cesgranrio cobra").
Idempotente. Relatório: dados/auditoria_apostilas/32_governanca_ti_cesgranrio.md
Uso (na pasta do app): python dados/auditoria_apostilas/aplicar_32_governanca_ti_cesgranrio.py
"""
import json
import os
import shutil
import sys

APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARQ = os.path.join(APP, "apostilas_conteudo.json")
BACKUP = os.path.join(APP, "apostilas_conteudo.backup_20261202_antes_governanca.json")
dados = json.load(open(ARQ, encoding="utf-8"))
ap = next(a for a in dados if a["title"] == "Manual: Gestão e Governança de TI")
S = ap["sections"]

if any(s["title"].startswith("19. Como a Cesgranrio") for s in S):
    print("Apostila de Governança de TI já atualizada para a Cesgranrio; nada a fazer.")
    sys.exit(0)

if not os.path.exists(BACKUP):
    shutil.copyfile(ARQ, BACKUP)


def sec(inicio):
    return next(s for s in S if s["title"].startswith(inicio))


def bul(secao, inicio):
    return next(b for b in secao["bullets"] if b[0].strip().startswith(inicio))


def trocar(txt, velho, novo):
    assert velho in txt, "trecho não encontrado: " + velho[:80]
    return txt.replace(velho, novo)


# ------------------------------------------------------------ 1. Governança pública
s1 = sec("1. Governança versus")
s1["bullets"].append([
    "Governança Pública: Decreto nº 9.203/2017 e Referencial do TCU",
    "O Decreto nº 9.203/2017 trata da governança da administração pública federal direta, autárquica e fundacional. Princípios (art. 3º): capacidade de resposta, integridade, confiabilidade, melhoria regulatória, prestação de contas e responsabilidade, e transparência. "
    "O Referencial Básico de Governança Organizacional do TCU organiza a governança em três mecanismos: liderança, estratégia e controle. "
    "Os dois são federais; servem de referência conceitual para órgãos estaduais, que seguem normas próprias."])

# ------------------------------------------------------------ 3. COBIT: APO09 e objetivos novos
s3 = sec("3. Modelo de Objetivos")
b = bul(s3, "Domínio de Gestão 1: APO")
b[1] = trocar(b[1], "APO09 (Contratos de Serviço)", "APO09 (Acordos de Serviço), APO10 (Fornecedores)")
b[1] = trocar(b[1], "APO13 (Segurança).", "APO13 (Segurança), APO14 (Dados, objetivo novo do COBIT 2019).")
b = bul(s3, "Domínio de Gestão 2: BAI")
b[1] = trocar(b[1], "BAI09 (Gerenciamento de Ativos).", "BAI09 (Gerenciamento de Ativos), BAI11 (Gerenciamento de Projetos, objetivo novo do COBIT 2019).")
s3["bullets"].append([
    "Novidades do COBIT 2019 em Relação ao COBIT 5",
    "Os 37 processos do COBIT 5 viraram 40 objetivos, com três novos: APO14 (Dados), BAI11 (Projetos, agora separado de programas) e MEA04 (Garantia). "
    "Os 'habilitadores' do COBIT 5 passaram a ser 'componentes', e surgiram os fatores de design e as áreas de foco (focus areas), como segurança cibernética, DevOps e pequenas e médias empresas."])

# ------------------------------------------------------------ 4 e 5. ITIL
s4 = sec("4. Framework ITIL 4")
s4["bullets"].append([
    "Ciclo de Vida da ITIL v3 (Vocabulário Ainda Cobrado)",
    "A ITIL v3 (2007, revisão 2011) organizava o gerenciamento de serviços em cinco estágios: Estratégia de Serviço, Desenho de Serviço, Transição de Serviço, Operação de Serviço e Melhoria Contínua de Serviço. "
    "Transição reunia mudança, liberação e implantação, configuração e ativos de serviço, validação e teste e conhecimento. "
    "A Cesgranrio ainda usa esse vocabulário: a questão 52 do BNDES 2024 (Desenvolvimento) fala em 'processos de transições de serviço' para a ITIL 'em sua versão atual'."])

s5 = sec("5. Práticas de Gerenciamento")
b = bul(s5, "Gerenciamento de Incidentes versus Problemas")
b[1] = trocar(b[1], "Problema: A CAUSA RAIZ desconhecida de um ou mais incidentes.",
              "Problema: a causa, ou causa potencial, de um ou mais incidentes (definição da ITIL 4).")
b[1] = b[1] + (" Erro conhecido: problema já analisado e ainda não resolvido. A prática tem três fases: identificação do problema, controle do problema (análise e soluções de contorno) e controle de erro (gestão dos erros conhecidos e da solução definitiva).")
b = bul(s5, "Habilitação de Mudança")
b[1] = b[1] + (" Nome da prática: 'controle de mudança' (change control) na publicação ITIL 4 Foundation de 2019 e 'habilitação de mudança' (change enablement) nos guias de prática posteriores. "
               "Indicadores típicos: número de RFC (requisições de mudança) aceitas e rejeitadas, reuniões do CAB (comitê consultivo de mudanças), mudanças bem-sucedidas, mudanças emergenciais e incidentes causados por mudança. "
               "Na questão 52 do BNDES 2024, reuniões do CAB e RFC aceitas e rejeitadas mediam a gestão de mudança; gestão de ativos, capacidade, planejamento de suporte e validação de testes eram os distratores.")

# ------------------------------------------------------------ 6. PMBOK
s6 = sec("6. Gerenciamento de Projetos")
b = bul(s6, "A Evolução do PMBOK")
b[1] = b[1] + (" O PMI publicou a 8ª edição em novembro de 2025: seis princípios (visão holística, valor, qualidade, liderança responsável, sustentabilidade e equipes empoderadas) e sete domínios de desempenho (governança, escopo, cronograma, finanças, partes interessadas, recursos e risco), com a volta de orientações de processo em forma não prescritiva. "
               "Estude a edição que o edital citar; questões recentes ainda cobram a 6ª e a 7ª.")
b = bul(s6, "Método do Caminho Crítico")
b[1] = trocar(b[1], "Atividades no Caminho Crítico possuem FOLGA TOTAL IGUAL A ZERO (qualquer atraso em atividade crítica atrasa o término de todo o projeto).",
              "Atividades no caminho crítico têm, em geral, folga total igual a zero: qualquer atraso nelas atrasa o término do projeto. A folga pode ser negativa quando uma data imposta é anterior à data calculada (PMBOK 6ª ed., seção 6.5.2.2). "
              "Cálculo: ida (início e término mais cedo) e volta (início e término mais tarde); folga total = início mais tarde menos início mais cedo.")
b = bul(s6, "Gerenciamento do Valor Agregado")
b[1] = b[1] + (" Outras fórmulas: Estimativa para Terminar (EPT) = ENT menos CR; Variação no Término (VNT) = ONT menos ENT; Índice de Desempenho para Término (IDPT) = (ONT menos VA) dividido por (ONT menos CR). "
               "ENT quando a variação é atípica: CR mais (ONT menos VA); quando custo e prazo pesam juntos: CR mais (ONT menos VA) dividido por (IDC vezes IDP). "
               "Exemplo: ONT 100 mil, VP 50 mil, VA 40 mil e CR 50 mil. IDC = 0,8 e IDP = 0,8 (acima do custo e atrasado); ENT típica = 100 mil dividido por 0,8 = 125 mil; VNT = menos 25 mil.")

# ------------------------------------------------------------ 7. Scrum
s7 = sec("7. Metodologia Ágil")
b = bul(s7, "Os 3 Papéis")
b[0] = "As 3 Responsabilidades (Accountabilities) do Scrum Team"
b[1] = trocar(b[1], "atuando como Líder-Servidor que remove impedimentos da equipe",
              "atuando como líder que serve ao Scrum Team e à organização e que provoca a remoção de impedimentos (o Guia de 2020 retirou a expressão 'líder-servidor')")
b[1] = trocar(b[1], "(auto-organizáveis e multifuncionais)",
              "(o Guia de 2020 trocou 'auto-organizável' por 'autogerenciável': o Scrum Team inteiro é multifuncional e autogerenciável, sem subtimes nem hierarquia)")
b = bul(s7, "Os 5 Eventos do Scrum")
b[1] = b[1] + (" Limites de tempo para Sprint de um mês (proporcionalmente menores em Sprints mais curtas): Planning até 8 horas, Review até 4 horas, Retrospective até 3 horas. "
               "Para vários times no mesmo produto, o Nexus acrescenta o Time de Integração Nexus (BNDES 2024, Desenvolvimento, questão 48); veja a seção 25 da apostila de Engenharia de Software.")

# ------------------------------------------------------------ 8. XP
s8 = sec("8. Métodos Ágeis")
b = bul(s8, "Extreme Programming")
b[1] = b[1] + " Valores do XP: comunicação, simplicidade, feedback, coragem e respeito. Outras práticas: jogo do planejamento, pequenas versões, design simples, cliente presente, ritmo sustentável e padrões de codificação."

# ------------------------------------------------------------ 9. CMMI
s9 = sec("9. Modelos de Maturidade")
b = bul(s9, "CMMI V2.0")
b[0] = "CMMI (V2.0 e V3.0)"
b[1] = b[1] + (" Desde a V2.0 existe também o nível de maturidade 0 (Incompleto). A versão atual é a CMMI V3.0, lançada pelo CMMI Institute em abril de 2023, que mantém a escala e amplia os domínios (inclusive dados, pessoas e trabalho virtual). "
               "Para a prova, os cinco níveis de 1 a 5 continuam sendo o núcleo cobrado.")

# ------------------------------------------------------------ 10. Pegadinha do caminho crítico
s10 = sec("10. Armadilhas")
b = bul(s10, "Pegadinha 6")
b[0] = "Pegadinha 6: Caminho Crítico tem Folga Zero (em Geral)"
b[1] = "O caminho crítico é a sequência mais longa de atividades dependentes; suas folgas são normalmente iguais a zero, e podem ser negativas quando há data imposta. Folga positiva indica atividade fora do caminho crítico."

# ------------------------------------------------------------ 12. Contratações: art. 114
s12 = sec("12. Contratações de TIC")
b = bul(s12, "Prazo dos contratos")
b[1] = b[1] + " Exceção para TIC: o contrato que prever a operação continuada de sistemas estruturantes de tecnologia da informação pode ter vigência máxima de 10 anos (art. 114)."

# ------------------------------------------------------------ 13. ROI da questão 51
s13 = sec("13. Gestão Financeira")
b = bul(s13, "ROI")
b[1] = b[1] + (" Exemplo da questão 51 do BNDES 2024 (Desenvolvimento): receita adicional de R$ 445.890,00; custos do projeto em marketing (R$ 23.340,00), sistema operacional (R$ 60.230,00) e treinamento (R$ 30.120,00), total de R$ 113.690,00. "
               "ROI = (445.890 menos 113.690) dividido por 113.690 = 2,922, ou 292,20%. Os gastos lançados em projetos antigos (seleção de pessoal e material de expediente) ficam de fora; incluí-los leva ao distrator de 202,40%.")

# ------------------------------------------------------------ 16. IN 94/2022: DFD e Mapa de Riscos
s16 = sec("16. Aprofundamento")
b = bul(s16, "Sequência dos Artefatos")
b[1] = trocar(b[1], "1. Documento de Oficialização da Demanda (DOD): a área requisitante formaliza a necessidade;",
              "1. Documento de Formalização da Demanda (DFD): a área requisitante detalha a necessidade (art. 10; o nome 'Documento de Oficialização da Demanda', DOD, era o das normas anteriores, IN SGD/ME nº 1/2019 e IN SLTI nº 4/2014);")
b[1] = trocar(b[1], "3. Análise de Riscos: identifica riscos",
              "3. Mapa de Gerenciamento de Riscos: identifica riscos")

# ------------------------------------------------------------ novas seções antes das referências
ref = S.pop()
assert ref["title"].startswith("17. Referências")

S.append({
    "title": "17. Governança de Dados (DAMA-DMBOK)",
    "content": "A governança de dados exerce autoridade, controle e decisão compartilhada sobre a gestão dos dados como ativo. O DAMA-DMBOK 2 (DAMA International, 2017) é o guia de referência, e a Cesgranrio o cobra no perfil de Desenvolvimento (BNDES 2024, questão 67).",
    "bullets": [
        ["Roda do DAMA: 11 Áreas de Conhecimento",
         "No centro, a governança de dados. Ao redor: arquitetura de dados; modelagem e design; armazenamento e operações; segurança de dados; integração e interoperabilidade; documentos e conteúdo; dados mestres e de referência; data warehousing e BI; metadados; qualidade de dados."],
        ["Papéis",
         "Dono dos dados (data owner): responde pela área de negócio e decide sobre os dados. Administrador ou curador (data steward): cuida das definições, regras e qualidade no dia a dia. Custodiante (data custodian): equipe técnica que guarda e opera os dados. Conselho ou comitê de governança de dados: define políticas e resolve conflitos."],
        ["Qualidade de Dados",
         "Dimensões usuais: completude, exatidão (acurácia), consistência, atualidade (tempestividade), validade e unicidade. O monitoramento é contínuo e usa indicadores, que orientam ações corretivas e de melhoria. "
         "Na questão 67, os distratores diziam que o monitoramento ocorre só depois de uma decisão errada ou a cada dez anos, ou o confundiam com interoperabilidade e controle de acesso."],
    ],
    "tip": ["Governança de Dados Decide, Gestão de Dados Executa",
            "A mesma lógica do COBIT vale para os dados: a governança define políticas, papéis e indicadores; a gestão aplica no dia a dia. Qualidade é medida continuamente, e não auditada de tempos em tempos."],
})

S.append({
    "title": "18. Governo Digital, Governança Pública e Políticas Públicas",
    "content": "O CNU 2024 (bloco 2, Tecnologia, Dados e Informação) e as básicas do BNDES 2024 trouxeram questões de governo digital e de políticas públicas para o perfil de TI. As normas abaixo são federais; a Lei do Governo Digital alcança estados que a adotarem por ato próprio.",
    "bullets": [
        ["Lei nº 14.129/2021 (Lei do Governo Digital)",
         "Dispõe sobre princípios, regras e instrumentos para aumentar a eficiência da administração pública, por meio da desburocratização, da inovação, da transformação digital e da participação do cidadão (art. 1º). "
         "Aplica-se à União e às administrações dos demais entes que adotarem seus comandos por atos normativos próprios (art. 2º, III)."],
        ["Decreto nº 10.332/2020 e Decreto nº 11.260/2022",
         "O Decreto nº 10.332/2020 instituiu a Estratégia de Governo Digital 2020-2022. Previa a instituição de Comitê de Governança Digital nos órgãos e entidades e atribuía à Secretaria de Governo Digital a aprovação dos planos de transformação digital (CNU 2024, bloco 2, questões 13 e 20). "
         "O Decreto nº 11.260/2022 alterou essas regras e determinou que a elaboração da Estratégia Nacional de Governo Digital observe, entre outros pontos, a Política de Dados Abertos (questão 15)."],
        ["Estratégias de 2024 a 2027",
         "Decreto nº 12.069/2024: Estratégia Nacional de Governo Digital 2024-2027 e Rede Gov.br, voltada à cooperação entre União, estados e municípios. "
         "Decreto nº 12.198/2024: Estratégia Federal de Governo Digital 2024-2027 e Infraestrutura Nacional de Dados, para o Executivo federal, com planos de transformação digital nos órgãos."],
        ["Ciclo de Políticas Públicas",
         "Na versão de Secchi: identificação do problema, formação da agenda, formulação de alternativas, tomada de decisão, implementação, avaliação e extinção. "
         "Implementação é a fase em que a decisão vira ação, com instrumentos como regulamentação, desregulamentação, legalização, incentivos e prestação direta (BNDES 2024, básicas, questão 7). Priorizar problemas é agenda; usar indicadores para acompanhar resultados é monitoramento e avaliação."],
        ["Critérios de Avaliação",
         "Economicidade: menor custo dos insumos. Eficiência: relação entre produtos e recursos usados. Eficácia: alcance das metas previstas. Efetividade: impacto, ou seja, redução do problema e melhoria do bem-estar da população (BNDES 2024, básicas, questão 17). Equidade: distribuição justa dos benefícios entre grupos."],
    ],
    "tip": ["Eficácia, Eficiência e Efetividade",
            "Eficiência olha os meios (fazer com menos). Eficácia olha a meta (fazer o que se prometeu). Efetividade olha a sociedade (mudar a realidade). A Cesgranrio descreve o conceito e pede o nome."],
})

S.append({
    "title": "19. Como a Cesgranrio Cobra Governança e Gestão de TI",
    "content": "Base: questões reais do banco do simulado, BNDES 2024 (Desenvolvimento 48, 51, 52 e 67; básicas 7 e 17) e CNU 2024 (bloco 2, questões 13, 15 e 20). Todas são de múltipla escolha com cinco alternativas, partem de um caso curto e pedem um conceito, um nome ou um cálculo.",
    "bullets": [
        ["1. Caso Prático com Cálculo e Dado Sobrando",
         "Na questão de ROI, parte dos gastos era de projetos antigos e devia ficar de fora; incluí-la dava um distrator exato (202,40%). Separe o que pertence ao investimento antes de calcular. O mesmo cuidado vale para EVA, TCO e caminho crítico."],
        ["2. Indicador ou Artefato para Identificar a Prática",
         "A banca descreve indicadores (reuniões do CAB, RFC aceitas e rejeitadas) e pergunta a que prática servem. Associe cada artefato à sua prática: RFC e CAB, mudança; KEDB e erro conhecido, problema; SLA, nível de serviço; CMDB, configuração."],
        ["3. Nome Exato do Framework",
         "No Nexus, a resposta era 'Time de Integração Nexus'; os distratores inventavam papéis plausíveis ('Nexus Boss', 'Dono da Integração'). Nas normas de governo digital, a resposta era 'Comitê de Governança Digital' e 'Política de Dados Abertos'. Decore os nomes oficiais."],
        ["4. Uma Afirmação Correta entre Absolutas",
         "Na questão de qualidade de dados, as erradas diziam 'apenas quando houver evidências' e 'apenas a cada dez anos'. Desconfie de 'apenas', 'somente' e 'nunca'."],
        ["5. Vocabulário de Versões Antigas",
         "A banca diz 'ITIL em sua versão atual' e usa termos da v3 (transição de serviço). Saiba os dois vocabulários e escolha pelo conceito, não pela grife da versão."],
    ],
    "tip": ["Estratégia de Prova",
            "Treine ROI, EVA e caminho crítico à mão; associe artefatos e indicadores às práticas da ITIL; decore os domínios e objetivos do COBIT, os eventos e as responsabilidades do Scrum e os nomes oficiais das normas de governo digital."],
})

ref["title"] = "20. Referências e Conferência"
ref["content"] = ("Conferência realizada em 21/09/2026, com aprofundamento em 22/09/2026 (seção 16) e revisão para o padrão Cesgranrio em 02/12/2026 "
                  "(seções 17 a 19 e ajustes nas anteriores). Os itens indicados como conferir dependem de texto pago ou de versão vigente.")
b = bul(ref, "Referências")
b[1] = b[1] + (" Revisão de 02/12/2026: PMBOK Guide 8ª edição (PMI, 2025); CMMI V3.0 (CMMI Institute, 2023); Scrum Guide 2020 e Nexus Guide; DAMA-DMBOK 2 (2017); "
               "Lei nº 14.129/2021; Decretos nº 9.203/2017, 10.332/2020, 11.260/2022, 12.069/2024 e 12.198/2024; Lei nº 14.133/2021, art. 114; IN SGD/ME nº 94/2022, art. 10; "
               "TCU, Referencial Básico de Governança Organizacional; Secchi, Políticas Públicas.")
ref["bullets"].append(
    ["Corrigido na revisão de 02/12/2026",
     "APO09 (acordos de serviço); definição de problema na ITIL 4; nome da prática de mudanças; Guia do Scrum 2020 (autogerenciável, sem 'líder-servidor'); folga do caminho crítico; CMMI V3.0 e nível 0; DFD e Mapa de Gerenciamento de Riscos na IN 94/2022; PMBOK 8ª edição."])
b = bul(ref, "A conferir")
b[1] = b[1] + " Revisão de 02/12/2026: se o Decreto nº 12.198/2024 revogou o Decreto nº 10.332/2020; regras de governo digital da Bahia; edição do PMBOK no edital."
S.append(ref)

ap["subtitle"] = ("COBIT 2019, ITIL 4, PMBOK 6ª, 7ª e 8ª Ed., Scrum, Kanban, XP, CMMI, MPS.BR, PETIC/PDTIC, Contratações de TIC (Lei 14.133), "
                  "TCO/ROI/FinOps, BPMN/DMN, Lean/Six Sigma, Governança de Dados, Governo Digital e como a Cesgranrio cobra")

json.dump(dados, open(ARQ, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(f"Apostila de Governança de TI atualizada: {len(S)} seções.")
