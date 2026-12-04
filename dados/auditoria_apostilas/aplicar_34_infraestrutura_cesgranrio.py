"""Fase E do PLANO_MODO_CESGRANRIO.md: apostila de Infraestrutura de TI, Datacenter, Computação em Nuvem e DevOps.

1. Correções da releitura de 03/12/2026: MTBF descrito como de "sistema operacional" reparável; nomenclatura da
   TIA-942 (Rated 1 a 4) e do Uptime Institute (Tier I a IV); zoning hard e soft (forma de imposição, não critério);
   GitLab Runner (vários executores, não só Docker); RAID 10 sem número mínimo de discos; dois títulos de dica que
   citavam a FGV; grafia de Elasticsearch e Red Hat; percentual escrito por extenso; ponto de exclamação em dica.
2. Acréscimos guiados pelas 7 questões reais da Cesgranrio no banco: CNU 2024, bloco 2, questões 24 (threads),
   27 (escalonamento não preemptivo) e 28 (alocação encadeada), importadas no lote B7; BNDES 2024, Desenvolvimento,
   41 (conteinerização e orquestração) e 53 (DRaaS); BNDES 2024, Cibersegurança, 61 (opções de montagem do /tmp,
   CIS RHEL 9) e 63 (tamanho de senha, CIS Windows Server 2019). Seções novas 18 (fundamentos de sistemas
   operacionais) e 19 ("Como a Cesgranrio cobra"); referências passam a 20.
Idempotente. Relatório: dados/auditoria_apostilas/34_infraestrutura_cesgranrio.md
Uso (na pasta do app): python dados/auditoria_apostilas/aplicar_34_infraestrutura_cesgranrio.py
"""
import json
import os
import shutil
import sys

APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARQ = os.path.join(APP, "apostilas_conteudo.json")
BACKUP = os.path.join(APP, "apostilas_conteudo.backup_20261203_antes_infraestrutura.json")
with open(ARQ, encoding="utf-8") as f:
    dados = json.load(f)
ap = next(a for a in dados if a["title"] == "Manual: Infraestrutura de TI, Datacenter, Computação em Nuvem e DevOps")
S = ap["sections"]

if any(s["title"].startswith("19. Como a Cesgranrio") for s in S):
    print("Apostila de Infraestrutura já atualizada para a Cesgranrio; nada a fazer.")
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


# ------------------------------------------------------------ 1. TIA-942: Rated x Tier
s1 = sec("1. Ambientes de Datacenter")
b = bul(s1, "Norma ANSI/TIA/EIA-942")
b[0] = "Norma ANSI/TIA-942"
b[1] = b[1] + (" Desde 2014 a TIA-942 classifica as instalações em Rated 1 a Rated 4; o termo Tier, com algarismos romanos, é do Uptime "
               "Institute, que certifica projeto e construção por critérios próprios. Na prova, os dois vocabulários aparecem como equivalentes "
               "em nível de redundância, mas as entidades e os processos de certificação são distintos.")

# ------------------------------------------------------------ 2. RAID 10 e capacidade útil
s2 = sec("2. Armazenamento Corporativo")
b = bul(s2, "Níveis de RAID")
b[1] = trocar(b[1], "RAID 10 / 1+0 (Combinação de espelhamento e striping, alto IOPS e alta resiliência).",
              "RAID 10 / 1+0 (combinação de espelhamento e striping, mínimo de 4 discos, alto IOPS; tolera a falha de um disco por par espelhado, "
              "mas não a perda dos dois discos do mesmo par). Capacidade útil com n discos iguais: RAID 0, n; RAID 1 e RAID 10, metade; "
              "RAID 5, n menos 1; RAID 6, n menos 2. Exemplo: seis discos de 4 TB dão 20 TB em RAID 5, 16 TB em RAID 6 e 12 TB em RAID 10.")

# ------------------------------------------------------------ 3. MTBF e dica
s3 = sec("3. Alta Disponibilidade")
b = bul(s3, "Indicadores de Disponibilidade")
b[1] = trocar(b[1], "falhas sucessivas de um sistema operacional reparável", "falhas sucessivas de um sistema reparável")
b = bul(s3, "Cálculo Numérico de Disponibilidade")
b[1] = trocar(b[1], "atinge noventa e nove vírgula novecentos e noventa e nove porcento (cinco noves de disponibilidade, correspondente a cerca de 5 minutos de parada por ano).",
              "atinge 99,999% (cinco noves de disponibilidade, cerca de 5 minutos de parada por ano). Alguns autores definem MTBF como MTTF "
              "mais MTTR e escrevem A = MTTF / (MTTF + MTTR); use a definição dada no enunciado.")
s3["tip"][0] = "Fórmula de Disponibilidade"

# ------------------------------------------------------------ 4. Grafia do Elasticsearch
s4 = sec("4. Centros de Operação")
for b in s4["bullets"]:
    b[1] = b[1].replace("ElasticSearch", "Elasticsearch")
s4["tip"][1] = s4["tip"][1].replace("ElasticSearch", "Elasticsearch")

# ------------------------------------------------------------ 5. Dica sem banca
s5 = sec("5. Computação em Nuvem")
s5["tip"][0] = "Pegadinha sobre o NIST SP 800-145"

# ------------------------------------------------------------ 6. KVM
s6 = sec("6. Virtualização de Servidores")
s6["tip"][1] = s6["tip"][1] + (" A classificação do KVM não é unânime: alguns autores o tratam como híbrido, por rodar dentro de um sistema "
                               "operacional completo; siga o que a questão afirmar.")

# ------------------------------------------------------------ 7. Conteinerização x orquestração (BNDES desenv 41)
s7 = sec("7. Contêineres e Microsserviços")
s7["bullets"].append([
    "Conteinerização versus Orquestração",
    "Ferramentas de conteinerização (Docker, Podman) criam imagens e executam contêineres que empacotam a aplicação e suas dependências. "
    "Ferramentas de orquestração (Kubernetes, Docker Swarm, Nomad) distribuem os contêineres por um cluster, escalam réplicas, recuperam falhas "
    "e expõem serviços. Podman é motor de contêineres sem daemon central, que roda contêineres sem privilégio de root e aceita comandos "
    "compatíveis com o Docker. Os formatos de imagem e de execução seguem a OCI (Open Container Initiative); containerd e CRI-O são os "
    "runtimes usados pelo Kubernetes. Na questão 41 do BNDES 2024 (Desenvolvimento), quatro alternativas trocavam os papéis ou chamavam o "
    "Podman de orquestrador."])

# ------------------------------------------------------------ 8. Grafia do Red Hat e etcd
s8 = sec("8. Orquestração de Contêineres")
b = bul(s8, "Plataformas de Gerenciamento")
b[1] = trocar(b[1], "RedHat OpenShift", "Red Hat OpenShift")
s8["tip"][1] = s8["tip"][1] + " O etcd mantém a consistência entre seus membros pelo algoritmo de consenso Raft, por isso costuma rodar com número ímpar de nós (3 ou 5)."

# ------------------------------------------------------------ 9. GitLab Runner e Terraform
s9 = sec("9. Integração e Entrega Contínua")
b = bul(s9, "Pipelines com GitLab CI/CD")
b[1] = trocar(b[1], "(agentes que operam isolados em contêineres Docker)",
              "(agentes que executam os jobs por meio de executores, como shell, Docker ou Kubernetes)")
s9["bullets"].append([
    "Terraform e Declarativo versus Imperativo",
    "Terraform descreve a infraestrutura em HCL de forma declarativa (o estado desejado), usa provedores para cada nuvem ou serviço e guarda "
    "um arquivo de estado (state) que relaciona o código aos recursos criados. Ciclo: init, plan (mostra as mudanças) e apply (aplica). "
    "No estilo imperativo, o código diz os passos; no declarativo, o resultado. O Ansible combina os dois: as tarefas são executadas em ordem, "
    "mas cada módulo declara o estado que deve existir."])

# ------------------------------------------------------------ 11. Opções de montagem (CIS RHEL 9, ciber 61)
s11 = sec("11. Linux (Red Hat)")
s11["bullets"].append([
    "Hardening de Sistemas de Arquivos: Opções de Montagem",
    "O CIS Red Hat Enterprise Linux 9 Benchmark recomenda o /tmp em partição separada, montada com nodev (impede arquivos especiais de "
    "dispositivo de bloco ou de caractere), nosuid (ignora os bits setuid e setgid) e noexec (impede a execução de binários). As opções vão no "
    "/etc/fstab ou na unidade tmp.mount do systemd. Na questão 61 do BNDES 2024 (Cibersegurança), as alternativas erradas inventavam nomes "
    "parecidos: nosetuid, norun, nospecdev e nofork."])

# ------------------------------------------------------------ 12. Senhas (CIS Windows Server 2019, ciber 63)
s12 = sec("12. Windows Server")
s12["bullets"].append([
    "Hardening do Windows Server: Política de Senhas",
    "O CIS Microsoft Windows Server 2019 Benchmark recomenda comprimento mínimo de senha de 14 ou mais caracteres, contra ataques de dicionário "
    "e de força bruta (BNDES 2024, Cibersegurança, questão 63). A política de senhas e de bloqueio de conta do domínio é definida por GPO no "
    "nível do domínio; políticas diferentes para grupos específicos usam as Políticas de Senha Refinadas (Fine-Grained Password Policies, "
    "objetos PSO)."])

# ------------------------------------------------------------ 14. DRaaS (BNDES desenv 53)
s14 = sec("14. Backup, Replicação")
s14["bullets"].append([
    "Recuperação de Desastres como Serviço",
    "No DRaaS (Disaster Recovery as a Service), o provedor hospeda a réplica do ambiente e implementa e orquestra a recuperação quando ocorre "
    "o desastre, retomando sistemas na nuvem com o mínimo de interrupção. O BaaS (Backup as a Service) guarda cópias de segurança, sem "
    "orquestrar a retomada. IaaS e PaaS oferecem infraestrutura e plataforma, sem plano de recuperação embutido (BNDES 2024, Desenvolvimento, "
    "questão 53, em que o distrator 'DRVMaaS' não existe). Locais de contingência tradicionais: site quente (pronto, com dados replicados), "
    "morno (equipamento parcial) e frio (só espaço e infraestrutura básica)."])

# ------------------------------------------------------------ 15. Zoning
s15 = sec("15. Tipos de Storage")
b = bul(s15, "Zoning e LUN masking")
b[1] = trocar(b[1], "pode ser por porta (hard) ou por WWN (soft).",
              "o critério pode ser a porta do switch ou o WWN do dispositivo. Os termos hard e soft dizem respeito à imposição: no hard zoning, "
              "o próprio hardware do switch bloqueia o tráfego fora da zona; no soft zoning, só o serviço de nomes deixa de anunciar os "
              "dispositivos. Associar 'hard' a porta e 'soft' a WWN é simplificação comum, mas imprecisa: switches atuais impõem em hardware "
              "também o zoning por WWN.")

# ------------------------------------------------------------ 17. Exclamação
s17 = sec("17. Aprofundamento")
s17["tip"][1] = trocar(s17["tip"][1], "dentro do SLO combinado!", "dentro do SLO combinado.")

# ------------------------------------------------------------ novas seções antes das referências
ref = S.pop()
assert ref["title"].startswith("18. Referências")

S.append({
    "title": "18. Fundamentos de Sistemas Operacionais",
    "content": "A matriz do edital associa sistemas operacionais a esta apostila, e a Cesgranrio dedicou 3 das 10 questões do Eixo 3 do CNU 2024 "
               "(bloco 2) à teoria clássica de sistemas operacionais, cobrada pelas definições do livro-texto (Silberschatz, Tanenbaum).",
    "bullets": [
        ["Processos e Estados",
         "Processo é um programa em execução, com espaço de endereçamento, registradores e recursos próprios, descrito pelo bloco de controle de "
         "processo (PCB). Estados: novo, pronto, executando, em espera (bloqueado) e terminado. A troca de contexto salva o estado de um "
         "processo e carrega o de outro; é custo puro, sem trabalho útil. No Unix, fork() cria um processo filho com cópia do espaço do pai, "
         "e exec() substitui o programa do processo."],
        ["Threads",
         "Thread é a unidade de execução dentro de um processo: cada uma tem pilha, contador de programa e registradores, e todas compartilham "
         "código, dados, arquivos abertos e espaço de endereçamento. Por isso a criação, a destruição e a comunicação são mais baratas que entre "
         "processos (CNU 2024, bloco 2, questão 24, em que fork(), ioctl() e malloc() eram distratores). Modelos de mapeamento entre threads de "
         "usuário e de núcleo: muitos para um, um para um e muitos para muitos."],
        ["Escalonamento da CPU",
         "Não preemptivo (cooperativo): o processo só deixa a CPU ao passar para espera ou ao terminar (CNU 2024, bloco 2, questão 27). "
         "Preemptivo: o sistema retira a CPU, por fim do quantum ou chegada de processo mais prioritário. Algoritmos: FCFS (ordem de chegada, "
         "sofre efeito comboio), SJF (menor job primeiro, ótimo para o tempo médio de espera; a versão preemptiva é o SRTF), prioridade (risco de "
         "inanição, resolvido por envelhecimento, o aging), round-robin (quantum fixo, voltado a tempo compartilhado) e filas multinível com ou "
         "sem retroalimentação. Métricas: tempo de retorno (turnaround), de espera e de resposta, vazão e utilização da CPU."],
        ["Exemplo Numérico de Escalonamento",
         "Processos P1, P2 e P3 chegam no instante 0, nessa ordem, com surtos de 24, 3 e 3 ms. FCFS: esperas de 0, 24 e 27 ms, média de 17 ms. "
         "SJF: ordem P2, P3, P1, esperas de 0, 3 e 6 ms, média de 3 ms. Round-robin com quantum de 4 ms: P1 roda de 0 a 4, P2 de 4 a 7, P3 de 7 a "
         "10 e P1 de 10 a 30; esperas de 6, 4 e 7 ms, média de cerca de 5,67 ms."],
        ["Sincronização e Impasse (Deadlock)",
         "Condição de corrida ocorre quando o resultado depende da ordem de acesso a dado compartilhado; a seção crítica exige exclusão mútua, "
         "obtida com mutex, semáforos (operações wait e signal, ou P e V) e monitores. Impasse exige as quatro condições de Coffman ao mesmo "
         "tempo: exclusão mútua, posse e espera, não preempção e espera circular. Tratamentos: prevenção (negar uma das condições), evitação "
         "(algoritmo do banqueiro, que só concede recursos em estado seguro), detecção e recuperação, ou ignorar o problema (algoritmo do avestruz)."],
        ["Gerência de Memória",
         "Paginação divide a memória lógica em páginas e a física em quadros do mesmo tamanho, eliminando fragmentação externa (resta a interna, "
         "na última página). A TLB guarda traduções recentes. Segmentação divide por unidades lógicas de tamanho variável e sofre fragmentação "
         "externa. Memória virtual carrega páginas sob demanda; a falta de página (page fault) traz a página do disco. Substituição: ótimo (teórico), "
         "FIFO (sujeito à anomalia de Belady, em que mais quadros podem gerar mais faltas) e LRU. Thrashing é o excesso de faltas de página que "
         "derruba o desempenho."],
        ["Alocação de Espaço em Disco",
         "Contígua: blocos seguidos; acesso direto rápido, mas fragmentação externa e dificuldade de crescer o arquivo. Encadeada: cada bloco "
         "aponta para o próximo; sem fragmentação externa, mas o acesso direto é ineficiente, porque exige percorrer a cadeia (CNU 2024, bloco 2, "
         "questão 28). FAT: os ponteiros ficam numa tabela, que pode ser mantida em memória e acelera o acesso. Indexada: um bloco de índice "
         "(o i-node no Unix) lista os blocos do arquivo, com acesso direto eficiente."],
        ["Entrada e Saída",
         "Três formas de E/S: programada (a CPU consulta o dispositivo em espera ativa, o polling), por interrupção (o dispositivo avisa a CPU ao "
         "terminar) e por DMA (o controlador transfere blocos direto para a memória e interrompe só no fim). Drivers isolam os detalhes de cada "
         "dispositivo; o spooling enfileira trabalhos para dispositivos dedicados, como impressoras."],
    ],
    "tip": ["Não Preemptivo Só Sai por Espera ou Término",
            "Fim do quantum e chegada de processo mais prioritário são casos de preempção. No esquema cooperativo, só a espera e o término "
            "liberam a CPU; um laço infinito prende a CPU indefinidamente."],
})

S.append({
    "title": "19. Como a Cesgranrio Cobra Infraestrutura e Sistemas Operacionais",
    "content": "Base: 7 questões reais do banco do simulado. CNU 2024, bloco 2, prova da tarde: 24 (threads), 27 (escalonamento não preemptivo) "
               "e 28 (alocação encadeada). BNDES 2024, Desenvolvimento: 41 (conteinerização e orquestração) e 53 (DRaaS). BNDES 2024, "
               "Cibersegurança: 61 (opções de montagem do /tmp) e 63 (tamanho mínimo de senha). Todas são de múltipla escolha com cinco alternativas.",
    "bullets": [
        ["1. Papéis Trocados entre Ferramentas",
         "Na questão 41, só uma alternativa atribuía corretamente o empacotamento ao Docker e a orquestração ao Kubernetes; as outras invertiam os "
         "papéis ou chamavam o Podman de orquestrador. Para cada ferramenta, saiba a categoria e a função principal."],
        ["2. Siglas e Opções Inventadas",
         "DRVMaaS (q. 53) e nosetuid, norun, nospecdev e nofork (q. 61) não existem. A banca mistura termos reais com nomes plausíveis; quem "
         "conhece o termo exato elimina as inventadas de imediato."],
        ["3. Literalidade de Documento Técnico",
         "As questões 61 e 63 citam o CIS Benchmark pela versão e pedem a recomendação exata (nodev, nosuid e noexec; senha de 14 ou mais "
         "caracteres). Guarde os números e os nomes das recomendações mais conhecidas."],
        ["4. Definição de Livro-Texto e Conceito Vizinho",
         "Nas questões de sistemas operacionais, os distratores são conceitos vizinhos corretos em outro contexto: preempção por prioridade e fim "
         "do quantum (q. 27), fragmentação externa, que é problema da alocação contígua (q. 28), fork(), que cria processo e não thread (q. 24)."],
        ["5. Requisitos Enumerados que Apontam um Conceito",
         "A questão 24 lista três requisitos (comunicação eficiente, criação barata, espaço de endereçamento compartilhado) e pede a unidade que "
         "atende a todos. Teste cada alternativa contra cada requisito; a que falha em um deles cai."],
    ],
    "tip": ["Estratégia de Prova",
            "Treine os cálculos de disponibilidade, RAID e escalonamento; decore a categoria de cada ferramenta (conteinerização, orquestração, "
            "IaC, CI/CD); revise as definições clássicas de sistemas operacionais e as recomendações de hardening mais citadas."],
})

ref["title"] = "20. Referências e Conferência"
ref["content"] = ("Conferência realizada em 21/09/2026, com aprofundamento em 22/09/2026 (seção 17) e revisão para o padrão Cesgranrio em "
                  "03/12/2026 (seções 18 e 19 e ajustes nas anteriores). Os itens indicados como conferir dependem de norma paga ou de versão do produto.")
b = bul(ref, "Referências")
b[1] = b[1] + (" Revisão de 03/12/2026: Silberschatz, Galvin e Gagne, Fundamentos de Sistemas Operacionais; Tanenbaum, Sistemas Operacionais "
               "Modernos; CIS Red Hat Enterprise Linux 9 Benchmark v1.0.0; CIS Microsoft Windows Server 2019 Standalone Benchmark v1.0.0; "
               "documentação do Podman, do Kubernetes, do etcd, do GitLab Runner e do Terraform; Open Container Initiative; cadernos e gabaritos "
               "oficiais do CNU 2024 (bloco 2, tarde) e do BNDES 2024 (Desenvolvimento e Cibersegurança).")
ref["bullets"].append(
    ["Corrigido na revisão de 03/12/2026",
     "MTBF de sistema reparável (não 'sistema operacional'); Rated 1 a 4 na TIA-942 e Tier I a IV no Uptime Institute; zoning hard e soft; "
     "executores do GitLab Runner; mínimo e tolerância do RAID 10; dicas sem nome de banca; grafias de Elasticsearch e Red Hat; percentual "
     "escrito em algarismos; ponto de exclamação em dica."])
b = bul(ref, "A conferir")
b[1] = b[1] + " Revisão de 03/12/2026: revisão vigente da ANSI/TIA-942; versões mais novas dos CIS Benchmarks, que podem mudar números."
S.append(ref)

ap["subtitle"] = ap["subtitle"] + ", Fundamentos de Sistemas Operacionais, Hardening (CIS) e como a Cesgranrio cobra"

with open(ARQ, "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False, indent=2)
print(f"Apostila de Infraestrutura atualizada: {len(S)} seções.")
