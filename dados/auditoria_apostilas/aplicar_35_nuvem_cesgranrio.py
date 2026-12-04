"""Fase E do PLANO_MODO_CESGRANRIO.md: apostila de Computação em Nuvem (AWS, Azure e Google Cloud).

1. Correções da releitura de 03/12/2026: Google Cloud Functions renomeado para Cloud Run functions (2024);
   instâncias spot tratadas como proibidas em qualquer produção (absoluto demais); descrição da criptografia de
   envelope ("armazena as duas juntas"); "significativo" sem estatística em dois trechos; ponto de exclamação em dica.
2. Acréscimos: Resolução CD/ANPD nº 19/2024 (transferência internacional), sub-redes regionais na Azure, siglas
   "as a Service" (com o duplo sentido de BaaS), DRaaS, ligação entre conteinerização e orquestração. Seções novas
   16 (casos resolvidos de arquitetura e custo) e 17 ("Como a Cesgranrio cobra", com o aviso de base pequena: só
   2 questões reais no banco, BNDES 2024, Desenvolvimento, 41 e 53); referências passam a 18.
Idempotente. Relatório: dados/auditoria_apostilas/35_nuvem_cesgranrio.md
Uso (na pasta do app): python dados/auditoria_apostilas/aplicar_35_nuvem_cesgranrio.py
"""
import json
import os
import shutil
import sys

APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARQ = os.path.join(APP, "apostilas_conteudo.json")
BACKUP = os.path.join(APP, "apostilas_conteudo.backup_20261203_antes_nuvem.json")
with open(ARQ, encoding="utf-8") as f:
    dados = json.load(f)
ap = next(a for a in dados if a["title"] == "Manual: Computação em Nuvem (AWS, Azure e Google Cloud)")
S = ap["sections"]

if any(s["title"].startswith("17. Como a Cesgranrio") for s in S):
    print("Apostila de Nuvem já atualizada para a Cesgranrio; nada a fazer.")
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


# ------------------------------------------------------------ 1. Siglas "as a Service"
s1 = sec("1. Fundamentos")
s1["bullets"].append([
    "Outras Siglas 'as a Service'",
    "Além de IaaS, PaaS e SaaS (as três do NIST), o mercado usa CaaS (contêineres como serviço), FaaS (funções, o serverless), DBaaS (banco de "
    "dados gerenciado), DaaS (desktop como serviço) e DRaaS (recuperação de desastres como serviço). BaaS tem dois sentidos: Backup as a Service "
    "e Backend as a Service; o contexto decide. Essas siglas são de mercado, não do NIST, e a banca mistura siglas reais com inventadas (na "
    "questão 53 do BNDES 2024, Desenvolvimento, 'DRVMaaS' não existe)."])

# ------------------------------------------------------------ 2. Resolução CD/ANPD nº 19/2024
s2 = sec("2. Nuvem Híbrida")
b = bul(s2, "Residência e transferência")
b[1] = b[1] + (" A Resolução CD/ANPD nº 19, de 23/08/2024, aprovou o Regulamento de Transferência Internacional de Dados e o texto das "
               "cláusulas-padrão contratuais, que devem ser adotadas integralmente por quem as escolher; cláusulas específicas dependem de "
               "aprovação da ANPD. Na ausência de decisão de adequação de país, as cláusulas-padrão tornaram-se o mecanismo mais usado.")

# ------------------------------------------------------------ 3. Sub-redes na Azure
s3 = sec("3. Redes na Nuvem")
b = bul(s3, "VPC ou VNet e sub-redes")
b[1] = trocar(b[1], "no Google Cloud, as sub-redes são regionais.",
              "no Google Cloud, as sub-redes são regionais; na Azure, a sub-rede pertence à VNet, que é regional, e pode abrigar recursos de "
              "várias zonas.")

# ------------------------------------------------------------ 5. Contêineres (BNDES desenv 41)
s5 = sec("5. Computação")
b = bul(s5, "Contêineres gerenciados")
b[1] = b[1] + (" Lembre a divisão cobrada na questão 41 do BNDES 2024 (Desenvolvimento): a conteinerização (Docker, Podman) empacota a "
               "aplicação; a orquestração (Kubernetes, e suas versões gerenciadas EKS, AKS e GKE) distribui, escala e recupera os contêineres.")

# ------------------------------------------------------------ 6 e 14. Cloud Run functions
s6 = sec("6. Serverless")
b = bul(s6, "Funções como serviço")
b[1] = trocar(b[1], "AWS Lambda, Azure Functions e Google Cloud Functions.",
              "AWS Lambda, Azure Functions e Google Cloud Run functions (nome adotado em 2024 pelo antigo Cloud Functions, que passou a rodar "
              "sobre a infraestrutura do Cloud Run).")
s14 = sec("14. Mapa de Equivalência")
b = bul(s14, "Computação e contêineres")
b[1] = trocar(b[1], "Funções: Lambda / Functions / Cloud Functions.", "Funções: Lambda / Functions / Cloud Run functions (antigo Cloud Functions).")

# ------------------------------------------------------------ 12. "significativo"
s12 = sec("12. Custos e FinOps")
s12["tip"][1] = trocar(s12["tip"][1], "que costuma ser significativo.", "que pode pesar na fatura.")

# ------------------------------------------------------------ 13. DRaaS (BNDES desenv 53)
s13 = sec("13. Alta Disponibilidade")
s13["bullets"].append([
    "DRaaS e BaaS",
    "No DRaaS (Disaster Recovery as a Service), um provedor terceiro hospeda a réplica do ambiente e implementa e orquestra a recuperação "
    "durante a crise, mantendo o acesso aos sistemas com o mínimo de interrupção. No BaaS (Backup as a Service), o provedor guarda as cópias, "
    "mas a retomada dos sistemas fica com o cliente. IaaS e PaaS oferecem recursos, sem plano de recuperação embutido (BNDES 2024, "
    "Desenvolvimento, questão 53)."])

# ------------------------------------------------------------ 15. Spot, reserva, envelope, dica
s15 = sec("15. Aprofundamento")
b = bul(s15, "Rightsizing e Instâncias Reservadas")
b[1] = trocar(b[1], "em troca de desconto significativo sobre o preço sob demanda",
              "em troca de desconto sobre o preço sob demanda (a AWS divulga até cerca de 72%; confira a tabela vigente)")
b = bul(s15, "Instâncias Spot")
b[1] = trocar(b[1], "nunca a sistemas de produção críticos de disponibilidade contínua.",
              "e não a cargas que não toleram interrupção, como o banco de dados principal de um sistema crítico. Em produção, aparecem em "
              "frotas sem estado que combinam capacidade spot e sob demanda, de modo que a perda de instâncias spot não derruba o serviço.")
b = bul(s15, "Criptografia de Envelope")
b[1] = trocar(b[1], "criptografa essa chave de dados com a chave mestra (o 'envelope') e armazena as duas juntas; isso permite rotacionar a chave mestra sem precisar recriptografar todos os dados já armazenados.",
              "cifra essa chave de dados com a chave mestra (o 'envelope') e guarda a chave de dados cifrada junto com os dados; a chave mestra "
              "não sai do KMS. Trocar a chave mestra exige, no máximo, recifrar as pequenas chaves de dados, e não os dados.")
s15["tip"] = ["Spot Só para Carga que Tolera Interrupção",
              "Instâncias spot podem ser retomadas pelo provedor com pouco aviso. Use-as em lotes, testes e frotas sem estado com reserva sob "
              "demanda; não as use como base única de banco de dados ou de sistema fiscal que precisa ficar no ar."]

# ------------------------------------------------------------ novas seções antes das referências
ref = S.pop()
assert ref["title"].startswith("16. Referências")

S.append({
    "title": "16. Casos Resolvidos de Arquitetura e Custo",
    "content": "Casos curtos no formato da Cesgranrio, que descreve um cenário e pede o modelo, a estratégia ou o número. Os preços são valores "
               "de exemplo, não tabelas de provedor.",
    "bullets": [
        ["1. Qual Modelo de Serviço",
         "Um órgão quer correio eletrônico pronto, sem administrar servidor nem aplicação: SaaS. Quer publicar o código de um sistema sem cuidar "
         "de sistema operacional: PaaS. Precisa de controle do sistema operacional para instalar um produto legado: IaaS. Quer rodar um trecho de "
         "código a cada arquivo recebido, pagando por execução: FaaS. Quer que um terceiro orquestre a retomada após desastre: DRaaS."],
        ["2. Qual Estratégia de Recuperação",
         "RTO de 24 horas e RPO de 24 horas, com orçamento curto: backup e restauração. RTO de algumas horas, com banco replicado e o resto ligado "
         "só na crise: pilot light. RTO de minutos com versão reduzida já em execução: warm standby. RTO e RPO próximos de zero: multissítio ativo/ativo, "
         "o mais caro."],
        ["3. Reserva ou Sob Demanda",
         "Exemplo: sob demanda a R$ 1,00 por hora; reserva de um ano com preço efetivo de R$ 0,60 por hora, cobrada pelas 8.760 horas do ano, "
         "R$ 5.256,00. Sob demanda sai mais barato enquanto o uso for menor que 5.256 horas no ano, isto é, 60% do tempo. Acima disso, a reserva compensa."],
        ["4. Disponibilidade em Duas Zonas",
         "Aplicação em duas zonas, cada uma com 99,9%, em paralelo: 1 menos 0,001 x 0,001 = 99,9999%. Se o tráfego passa por um balanceador "
         "regional de 99,99%, em série: 0,9999 x 0,999999, cerca de 99,9899%. O componente em série limita o conjunto."],
        ["5. Qual 'R' de Migração",
         "Mover a máquina virtual como está, para sair de um centro de dados com prazo curto: rehost. Trocar o banco próprio por banco gerenciado, "
         "sem mexer no código: replatform. Reescrever em microsserviços e funções: refactor. Trocar o sistema por um SaaS: repurchase. Desligar o "
         "que ninguém usa: retire."],
    ],
    "tip": ["Leia o Cenário Procurando o Critério",
            "Quem administra o sistema operacional decide entre IaaS e PaaS; RTO e RPO decidem a estratégia de recuperação; a taxa de uso decide "
            "entre reserva e sob demanda. Ache o critério no enunciado antes de olhar as alternativas."],
})

S.append({
    "title": "17. Como a Cesgranrio Cobra Computação em Nuvem",
    "content": "Aviso: a base é pequena. O banco do simulado tem só 2 questões reais da Cesgranrio sobre nuvem, ambas do BNDES 2024, "
               "Desenvolvimento: 41 (conteinerização e orquestração em microsserviços na nuvem) e 53 (modelo de serviço para recuperação de "
               "desastres). Os cadernos oficiais abertos já consultados (BNDES 2024 e CNU 2024) não trazem outras. Os padrões abaixo valem com essa ressalva.",
    "bullets": [
        ["1. Cenário de Empresa e Pergunta pelo Modelo",
         "As duas questões descrevem uma empresa (microsserviços em vários servidores na nuvem; plano de continuidade com provedor terceiro) e "
         "pedem o modelo ou a ferramenta que corresponde à descrição. O dado decisivo está numa expressão: 'implementará e orquestrará o plano "
         "de recuperação' aponta para DRaaS."],
        ["2. Siglas Vizinhas e Inventadas",
         "Na questão 53, IaaS, PaaS e BaaS são siglas reais que não correspondem ao caso, e DRVMaaS é inventada. Conhecer o que cada 'as a "
         "Service' entrega elimina quatro alternativas."],
        ["3. Papéis Trocados",
         "Na questão 41, as alternativas erradas trocavam conteinerização e orquestração entre Docker, Kubernetes e Podman. A banca testa se o "
         "candidato sabe a função de cada ferramenta, e não a sintaxe."],
        ["4. O Que Treinar Mesmo Sem Questão Real",
         "Como a base é pequena, cubra os conceitos que o padrão da banca sugere: características e modelos do NIST, responsabilidade compartilhada, "
         "estratégias de recuperação por RTO e RPO, modelos de compra e o mapa de equivalência de serviços. A seção 16 traz casos nesse formato."],
    ],
    "tip": ["Estratégia de Prova",
            "Em questão de nuvem da Cesgranrio, sublinhe no enunciado quem faz o quê (cliente ou provedor) e o que se pede (modelo, ferramenta, "
            "estratégia). A alternativa certa é a que corresponde exatamente a essa divisão de tarefas."],
})

ref["title"] = "18. Referências e Conferência"
ref["content"] = ("Conferência realizada em 21/09/2026, com aprofundamento em 22/09/2026 (seção 15) e revisão para o padrão Cesgranrio em "
                  "03/12/2026 (seções 16 e 17 e ajustes nas anteriores). Apostila criada a partir do programa SEFAZ-CE 2026 (FCC), área B02.")
b = bul(ref, "Referências")
b[1] = b[1] + (" Revisão de 03/12/2026: Resolução CD/ANPD nº 19/2024; Google Cloud, anúncio 'Cloud Functions is now Cloud Run functions' "
               "(2024) e notas de versão do Cloud Run functions; AWS, páginas de preços de Reserved Instances, Savings Plans e Spot; cadernos e "
               "gabaritos oficiais do BNDES 2024 (Desenvolvimento).")
ref["bullets"].append(
    ["Corrigido na revisão de 03/12/2026",
     "Cloud Functions renomeado para Cloud Run functions; spot deixou de ser vetado para toda produção (vale para cargas que não toleram "
     "interrupção); descrição da criptografia de envelope; 'significativo' sem estatística em dois trechos; ponto de exclamação em dica."])
b = bul(ref, "A conferir")
b[1] = trocar(b[1], "Regulamentação vigente da ANPD sobre transferência internacional.",
              "Atos da ANPD posteriores à Resolução CD/ANPD nº 19/2024 (decisões de adequação, cláusulas equivalentes, prorrogações).")
S.append(ref)

ap["subtitle"] = ap["subtitle"] + ", Casos Resolvidos e como a Cesgranrio cobra"

with open(ARQ, "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False, indent=2)
print(f"Apostila de Nuvem atualizada: {len(S)} seções.")
