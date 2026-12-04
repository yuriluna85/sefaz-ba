"""Fase B, lote B5b: Desenvolvimento, Banco de Dados, BI e IA (Cesgranrio, BNDES 2024, Prova 3).

Fonte: BNDES, Seleção Pública Edital nº 01/2024 (Fundação Cesgranrio), prova objetiva da manhã de
13/10/2024, Analista / Análise de Sistemas - Desenvolvimento (Prova 3). Caderno e "Gabarito Final, após
avaliação dos recursos" baixados da página oficial do BNDES em 01/12/2026.

Entram: 37, 39, 41, 43 a 50, 53, 54, 56, 59 a 68 e 70. Já estavam no banco: 40, 42, 51, 52 e 69.
Anuladas pela banca: 36 e 55. Fora por defeito do enunciado: 57 (a premissa diz que "var" tem escopo de
bloco, o que levaria às saídas 20 e 10, mas o gabarito oficial é 20 e 20, comportamento do var de
JavaScript) e 38 (afirma que a Temporal API foi introduzida no ECMAScript 2023, o que não procede).
Fora por tema: 58 (semidistribuição de Solomonoff).

Uso: python importar_cesgranrio_lote_b5b_desenvolvimento.py   (idempotente)
"""
import json
import os
import shutil
import sys
from datetime import date

BASE = os.path.dirname(os.path.abspath(__file__))
ARQ = os.path.join(BASE, "questions.json")
PREFIXO = "cesg_b5b_bndes2024_desenv_"
URL_PAGINA = "https://www.bndes.gov.br/wps/portal/site/home/quem-somos/trabalhar-no-bndes/concursos-selecao-publica-2024"


def perfil(subject):
    return dict(subject=subject, category="ti", cargos=["auditor_ti"], escopo="edital_ba_2022")


ES = perfil("Engenharia de Software")
ARQ_SW = perfil("Arquitetura de Software")
DEVOPS = perfil("Contêineres e DevOps")
CLOUD = perfil("Infraestrutura Cloud e DevOps")
SEG = perfil("Segurança da Informação")
GP = perfil("Gerenciamento de Projetos e Governança de TI")
IA = perfil("Inteligência Artificial e Machine Learning")
BD = perfil("Banco de Dados")
BI = perfil("Business Intelligence e Big Data")
GOVDADOS = perfil("Governança de Dados - DAMA-DMBOK")


def q(numero, prof, topic, question, options, correct, explanation, option_explanations, fundamento):
    return {
        "id": f"{PREFIXO}{numero}", "topic": topic,
        "source": f"Cesgranrio - BNDES (2024) - Analista / Análise de Sistemas - Desenvolvimento (Prova 3), questão {numero}",
        "question": question, "options": options, "correct": correct, "explanation": explanation,
        "option_explanations": option_explanations, "fundamento": fundamento,
        "banca": "CESGRANRIO", "certame": "BNDES 2024", "nivel": "superior",
        "gabarito_oficial_conferido": True, "gabarito_status": "definitivo", "origem": URL_PAGINA, "lote": "B5b",
        **prof,
    }


DIAS = "{SEGUNDA, TERCA, QUARTA, QUINTA, SEXTA, SABADO, DOMINGO}"

QUESTOES = [
    q(37, ES, "Java: enumeração pública",
      "Um desenvolvedor Java 21 precisa implementar uma enumeração chamada DiaDaSemana, que representa os dias da semana, de forma a garantir que esteja acessível em todos os pacotes usados no sistema.\n\nConsiderando-se esse contexto, qual extrato de código se deve usar para fazer essa implementação?",
      {"A": f"enum DiaDaSemana {DIAS}", "B": f"enumeration DiaDaSemana {DIAS}", "C": f"public enum DiaDaSemana {DIAS}",
       "D": f"enum DiaDaSemana: {DIAS}", "E": f"public enumeration DiaDaSemana {DIAS}"},
      "C",
      "Em Java, a palavra-chave é enum, e o modificador public torna o tipo acessível fora do pacote. Sem modificador, o acesso fica restrito ao pacote.",
      {"A": "Sintaxe válida, mas sem public a enumeração só é visível dentro do próprio pacote.",
       "B": "\"enumeration\" não é palavra-chave de Java.",
       "C": "Correta. public enum torna a enumeração acessível em todos os pacotes.",
       "D": "Os dois-pontos após o nome não fazem parte da sintaxe de enum em Java.",
       "E": "\"enumeration\" não existe em Java."},
      "Java: tipos enum e modificadores de acesso"),

    q(39, ES, "Concorrência: mutex",
      "Um programador está desenvolvendo um sistema de controle de estoque no qual múltiplos threads precisam atualizar a quantidade de produtos simultaneamente. Para garantir que a quantidade de produtos seja atualizada corretamente sem causar inconsistências, ele precisa utilizar uma primitiva de sincronização específica.\n\nConsiderando-se esse contexto, qual é a propriedade que caracteriza unicamente a primitiva de sincronização chamada 'mutex' e que a qualifica para garantir a condição desejada?",
      {"A": "Bloquear threads até que uma condição específica seja verdadeira.",
       "B": "Combinar exclusão mútua e variáveis de condição para gerenciar o acesso a recursos compartilhados.",
       "C": "Garantir que apenas um thread possa acessar o recurso de cada vez.",
       "D": "Permitir múltiplos threads acessarem o recurso até um limite definido.",
       "E": "Sincronizar a execução de múltiplos threads em pontos específicos do código."},
      "C",
      "Mutex (mutual exclusion) garante exclusão mútua: só um thread por vez entra na seção crítica que acessa o recurso compartilhado.",
      {"A": "Bloquear até uma condição ser verdadeira é o papel da variável de condição.",
       "B": "Combinar exclusão mútua com variáveis de condição descreve o monitor.",
       "C": "Correta. Um thread por vez no recurso: exclusão mútua.",
       "D": "Permitir vários threads até um limite é o semáforo contador.",
       "E": "Sincronizar threads em pontos do código é a barreira (barrier)."},
      "Sincronização de processos: mutex, semáforo, monitor, variável de condição e barreira"),

    q(41, DEVOPS, "Conteinerização (Docker) e orquestração (Kubernetes)",
      "Uma empresa de tecnologia está desenvolvendo uma nova aplicação que será baseada em microsserviços e distribuída em vários servidores na nuvem. Os líderes do projeto decidiram usar uma solução com orquestração de contêineres e precisam explicar como essa solução funciona para a equipe e para os clientes.\n\nConsiderando-se esse contexto, como descrever as funcionalidades que caracterizam as ferramentas de conteinerização e de orquestração?",
      {"A": "Ferramentas de conteinerização, como Docker, são responsáveis por criar e empacotar aplicações e suas dependências em contêineres isolados, enquanto ferramentas de orquestração, como Kubernetes, gerenciam a distribuição, o escalonamento automático e a resiliência desses contêineres em um cluster de servidores.",
       "B": "Ferramentas de orquestração, como Docker, permitem criar e empacotar aplicações em contêineres isolados, enquanto ferramentas de conteinerização, como Kubernetes, gerenciam a distribuição e escalonamento desses contêineres em um ambiente de produção.",
       "C": "Ferramentas de conteinerização, como Kubernetes, são responsáveis por gerenciar a distribuição e escalonamento dos contêineres em um cluster, enquanto ferramentas de orquestração, como Podman, criam e empacotam as aplicações em contêineres isolados.",
       "D": "Ferramentas de orquestração, como Podman, criam e empacotam contêineres isolados, enquanto ferramentas de conteinerização, como Docker, gerenciam a escalabilidade e a resiliência dos contêineres em um ambiente distribuído.",
       "E": "Ferramentas de conteinerização, como Docker, são usadas para criar uma rede de contêineres interligados, enquanto ferramentas de orquestração, como Kubernetes, servem apenas para monitorar o desempenho dos contêineres em um cluster."},
      "A",
      "A conteinerização (Docker, Podman) empacota a aplicação com suas dependências em imagens e contêineres isolados. A orquestração (Kubernetes) distribui esses contêineres no cluster, escala automaticamente e recupera falhas.",
      {"A": "Correta. Docker empacota; Kubernetes distribui, escala e garante resiliência.",
       "B": "Inverte os papéis: Docker é conteinerização e Kubernetes é orquestração.",
       "C": "Inverte de novo: Kubernetes orquestra e Podman é ferramenta de conteinerização.",
       "D": "Podman não é orquestrador, e Docker sozinho não é a ferramenta de orquestração de cluster.",
       "E": "Kubernetes faz muito mais que monitorar: agenda, escala e recupera contêineres."},
      "Contêineres e orquestração: Docker, Podman e Kubernetes"),

    q(43, ARQ_SW, "Padrões de projeto (GoF): Mediator",
      "Um desenvolvedor está trabalhando em um sistema onde o padrão Façade está sendo usado para encapsular como um conjunto de objetos interage de forma fracamente acoplada. Verificando as especificações, ele percebeu que esse padrão não atendia os requisitos do projeto, já que era necessário um comportamento cooperativo e um protocolo multidirecional, além de evitar que os objetos interagissem de forma explícita uns com os outros.\n\nConsiderando-se esse contexto, o desenvolvedor deve corrigir o sistema implementando o padrão",
      {"A": "Bridge", "B": "Composite", "C": "Decorator", "D": "Mediator", "E": "Strategy"},
      "D",
      "O Mediator centraliza a comunicação entre objetos que cooperam, num protocolo multidirecional, evitando que se refiram explicitamente uns aos outros. O Façade apenas simplifica, num sentido só, o acesso a um subsistema.",
      {"A": "Bridge separa abstração de implementação para que variem independentemente.",
       "B": "Composite trata objetos individuais e composições de forma uniforme (estrutura em árvore).",
       "C": "Decorator acrescenta responsabilidades a um objeto dinamicamente.",
       "D": "Correta. Mediator encapsula a interação cooperativa e multidirecional entre objetos.",
       "E": "Strategy encapsula algoritmos intercambiáveis."},
      "Padrões GoF: Façade versus Mediator"),

    q(44, ES, "Testes de software: teste de unidade",
      "Em um projeto de desenvolvimento de software, os desenvolvedores perceberam que, ao integrar diferentes módulos do sistema, o comportamento esperado não estava sendo alcançado. Os desenvolvedores notaram que as funções individuais dentro de cada módulo não estavam retornando os resultados esperados, mesmo antes da integração.\n\nPara identificar a origem dos problemas e corrigi-los, devem ser priorizados os testes de",
      {"A": "aceitação", "B": "independência", "C": "modularidade", "D": "carga", "E": "unidade"},
      "E",
      "Se as funções já falham isoladamente, antes da integração, o problema deve ser localizado com testes de unidade, que verificam cada função ou método separadamente.",
      {"A": "Teste de aceitação valida o sistema com o usuário, no fim; não localiza falha de função isolada.",
       "B": "\"Teste de independência\" não é um nível de teste reconhecido.",
       "C": "Modularidade é propriedade do projeto, não nível de teste.",
       "D": "Teste de carga avalia desempenho sob volume, não a correção da função.",
       "E": "Correta. Testes de unidade verificam cada função isoladamente."},
      "Níveis de teste: unidade, integração, sistema e aceitação"),

    q(45, ES, "Acoplamento entre módulos: acoplamento de conteúdo",
      "Analisando o projeto de um componente de software, uma equipe de qualidade determinou que ele modificava diretamente os dados internos de outro componente.\n\nEssa forma de acoplamento é conhecida como acoplamento",
      {"A": "de comunicação", "B": "de conteúdo", "C": "de controle", "D": "externo", "E": "funcional"},
      "B",
      "Acoplamento de conteúdo, o pior tipo, ocorre quando um módulo acessa ou modifica diretamente os dados internos de outro.",
      {"A": "\"Comunicação\" é tipo de coesão (módulos que operam sobre os mesmos dados), não de acoplamento.",
       "B": "Correta. Modificar dados internos de outro componente é acoplamento de conteúdo.",
       "C": "Acoplamento de controle ocorre quando um módulo passa sinal que dirige a lógica de outro.",
       "D": "Acoplamento externo é a dependência de formato ou protocolo externo comum.",
       "E": "\"Funcional\" é o melhor tipo de coesão, não de acoplamento."},
      "Engenharia de software: tipos de acoplamento e de coesão"),

    q(46, ES, "Python: dicionário, conjunto e ordenação",
      "Considere o seguinte código Python 3:\n\nx = {'f': 1, 'g': 2, 'h': 1, 'i': 2, 'j': 3}\nx = list(x.values())\nx = set(x)\nx = sorted(x)\nprint(x)\n\nQual será o valor impresso pelo código?",
      {"A": "['f', 'g', 'h', 'i', 'j']", "B": "['1', '1', '2', '2', '3']", "C": "['f', 'g', 'h']", "D": "[1, 2, 1, 2, 3]", "E": "[1, 2, 3]"},
      "E",
      "values() retorna os valores [1, 2, 1, 2, 3]; set elimina repetidos, ficando {1, 2, 3}; sorted devolve uma lista ordenada: [1, 2, 3].",
      {"A": "Seriam as chaves, mas o código usa values().",
       "B": "Os valores são inteiros, não strings, e o set eliminaria repetidos.",
       "C": "Não são chaves, e sim valores.",
       "D": "Esquece que o set remove os repetidos.",
       "E": "Correta. Valores distintos ordenados: [1, 2, 3]."},
      "Python: dict.values(), set e sorted"),

    q(47, SEG, "Proxy reverso",
      "Um banco deve proteger seus servidores web contra ataques maliciosos, como DoS (Denial of Service) e tentativas de acesso não autorizado. A solução escolhida foi a implementação de um proxy reverso para melhorar a segurança e a gestão do tráfego.\n\nConsiderando-se esse contexto, a forma de implementar o proxy reverso se caracteriza por",
      {"A": "configurar um sistema que monitora o tráfego de rede em tempo real para detectar e alertar sobre atividades suspeitas ou maliciosas, sem bloquear imediatamente o tráfego.",
       "B": "criar um canal de comunicação seguro e criptografado entre os usuários e os servidores web, garantindo que os dados transmitidos estejam protegidos contra interceptação e modificação.",
       "C": "estabelecer uma rede privada para permitir que funcionários acessem os servidores web do banco de maneira segura e remota, protegendo os dados transmitidos de interceptação externa.",
       "D": "implantar um intermediário entre os usuários e os servidores web que recebe todas as solicitações dos usuários, verifica a legitimidade dessas solicitações e, se forem válidas, as encaminha para os servidores web.",
       "E": "implementar uma barreira de segurança que analisa o tráfego de entrada e saída da rede para permitir ou bloquear o acesso com base em um conjunto predefinido de regras."},
      "D",
      "O proxy reverso fica à frente dos servidores web: recebe as requisições dos clientes, filtra e, se válidas, encaminha aos servidores, escondendo-os e permitindo balanceamento, cache e proteção.",
      {"A": "Monitorar e alertar sem bloquear descreve um IDS.",
       "B": "Canal cifrado entre usuários e servidores descreve TLS.",
       "C": "Rede privada para acesso remoto de funcionários descreve VPN.",
       "D": "Correta. Intermediário que recebe, valida e encaminha as requisições aos servidores.",
       "E": "Barreira que permite ou bloqueia por regras descreve um firewall."},
      "Componentes de segurança: proxy reverso, IDS, TLS, VPN e firewall"),

    q(48, GP, "Scaled Agile: Nexus Integration Team",
      "Uma empresa especializada em desenvolvimento de software com metodologia ágil Scrum aceitou um contrato em que o tamanho do software desejado exige que seis times trabalhem simultaneamente. Decidiu-se usar conceitos de Scaled Agile para seguir no projeto, o que exige práticas adicionais ao Scrum tradicional. Investigando as possibilidades, a empresa escolheu implantar o Nexus, um framework de processo para múltiplos times Scrum trabalharem juntos. Para que sejam obtidos os melhores resultados no projeto, é necessário implantar no modo de trabalho da empresa um novo papel (accountability), adicional aos três papéis do Scrum que ela já implementa, com a finalidade de coordenar, de treinar e de supervisionar a aplicação do Nexus e a operação do Scrum.\n\nConsiderando-se esse contexto, é necessário criar o papel (accountability)",
      {"A": "Dono da Integração Nexus", "B": "Gerente de Produto Nexus", "C": "Nexus Boss", "D": "Planejador Integrado Nexus", "E": "Time de Integração Nexus"},
      "E",
      "O Nexus acrescenta ao Scrum o Time de Integração Nexus (Nexus Integration Team), responsável por garantir o incremento integrado e por coordenar, treinar e supervisionar a aplicação do Nexus e do Scrum.",
      {"A": "\"Dono da Integração Nexus\" não existe no framework.",
       "B": "O Nexus mantém um único Product Owner; não cria \"Gerente de Produto Nexus\".",
       "C": "\"Nexus Boss\" não existe; o Nexus não cria chefia hierárquica.",
       "D": "\"Planejador Integrado Nexus\" não existe; o Nexus tem o evento Nexus Sprint Planning.",
       "E": "Correta. Nexus Integration Team."},
      "Nexus Guide (Scrum.org): Nexus Integration Team"),

    q(49, ES, "Sistemas de numeração: soma em hexadecimal",
      "A representação e a aritmética hexadecimal são amplamente utilizadas para realizar operações de adição em sistemas de computação. Um exemplo importante é o cálculo de endereços de memória.\n\nA soma em hexadecimal dos números inteiros e positivos representados em hexadecimal por (3B7E)16 e (C8A5)16 resulta, na representação hexadecimal, em",
      {"A": "(E393)16", "B": "(66595)16", "C": "(F3DB)16", "D": "(10423)16", "E": "(03E3)16"},
      "D",
      "(3B7E)16 = 15.230 e (C8A5)16 = 51.365; soma 66.595, que em hexadecimal é (10423)16. Pela soma direta: E + 5 = 19 = 3 e vai 1; 7 + A + 1 = 18 = 2 e vai 1; B + 8 + 1 = 20 = 4 e vai 1; 3 + C + 1 = 16 = 0 e vai 1; resultado 10423.",
      {"A": "Não corresponde à soma correta dígito a dígito com os transportes.",
       "B": "66595 é o resultado em decimal; escrito como hexadecimal, é outro número.",
       "C": "Não corresponde à soma com os transportes corretos.",
       "D": "Correta. 15.230 + 51.365 = 66.595 = (10423)16.",
       "E": "Descarta o transporte final e erra os dígitos: a soma tem cinco dígitos hexadecimais."},
      "Aritmética em base 16"),

    q(50, ES, "Algoritmos em grafos: caminho mínimo (Dijkstra)",
      "Determinada empresa venceu a licitação de uma secretaria de transportes municipal para a implementação de um software que faz o cálculo da melhor rota, dentre diversas possíveis, para que o ônibus da prefeitura ligue os pontos inicial e final da linha mais frequentada com distância percorrida mínima.\n\nNesse contexto, o responsável pelo projeto resolveu utilizar um algoritmo consagrado de caminho mínimo, o algoritmo de",
      {"A": "Bubblesort", "B": "Dijkstra", "C": "Ford-Fulkerson", "D": "Kruskal", "E": "Quicksort"},
      "B",
      "Dijkstra calcula o caminho mínimo a partir de uma origem em grafos com pesos não negativos, como distâncias.",
      {"A": "Bubblesort é algoritmo de ordenação.",
       "B": "Correta. Dijkstra resolve caminho mínimo com pesos não negativos.",
       "C": "Ford-Fulkerson calcula fluxo máximo em redes.",
       "D": "Kruskal encontra árvore geradora mínima, que não é o mesmo que caminho mínimo entre dois pontos.",
       "E": "Quicksort é algoritmo de ordenação."},
      "Algoritmos em grafos: caminho mínimo, árvore geradora mínima e fluxo máximo"),

    q(53, CLOUD, "Modelos de serviço em nuvem: DRaaS",
      "Uma empresa financeira está elaborando um projeto para dar continuidade aos negócios de TI nas situações de recuperação de desastres, focando na parte de backup dos dados e na infraestrutura de TI. Para isso, a empresa permitirá que tais ações sejam sempre hospedadas em uma infraestrutura de nuvem, associada a um provedor de terceiros. Nesse modelo proposto, ocorrendo uma crise, esse provedor implementará e orquestrará o plano de recuperação de desastres, de modo a dar continuidade ao acesso e à funcionalidade dos sistemas, com o mínimo de interrupções nas operações.\n\nEsse tipo de recuperação de desastres utilizará o modelo de serviços",
      {"A": "IaaS", "B": "BaaS", "C": "DRaaS", "D": "DRVMaaS", "E": "PaaS"},
      "C",
      "No DRaaS (Disaster Recovery as a Service), o provedor replica dados e infraestrutura em nuvem e executa e orquestra o plano de recuperação quando ocorre o desastre.",
      {"A": "IaaS oferece infraestrutura (servidores, rede, armazenamento), sem orquestrar a recuperação de desastres.",
       "B": "BaaS (Backup as a Service) cuida de cópias de segurança, sem orquestrar a retomada dos sistemas.",
       "C": "Correta. DRaaS: o provedor implementa e orquestra a recuperação de desastres.",
       "D": "\"DRVMaaS\" não é modelo de serviço reconhecido.",
       "E": "PaaS oferece plataforma para desenvolver e executar aplicações."},
      "Modelos de serviço em nuvem: IaaS, PaaS, SaaS, BaaS e DRaaS"),

    q(54, IA, "Lógica fuzzy",
      "A lógica fuzzy é uma extensão da lógica booleana. Embora as técnicas de controle possam ser implementadas por modelos matemáticos, as implementações baseadas na lógica fuzzy apresentam um melhor desempenho.\n\nQual é o aspecto fundamental da lógica fuzzy?",
      {"A": "É ideal para sistemas em que as variáveis de entrada têm limites bem definidos e não variam.",
       "B": "Permite modelar situações em que os limites entre categorias são difusos e não nitidamente definidos.",
       "C": "Requer que todas as regras sejam expressas em termos de \"se-então\" para funcionar corretamente.",
       "D": "Utiliza sempre conjuntos crisp para representar valores de entrada e saída.",
       "E": "Utiliza somente funções lineares para representar a pertinência dos elementos aos conjuntos fuzzy."},
      "B",
      "Na lógica fuzzy, a pertinência a um conjunto é um grau entre 0 e 1, o que permite modelar categorias de fronteira imprecisa (como \"alto\" ou \"quente\").",
      {"A": "Limites bem definidos são o terreno da lógica clássica; a fuzzy serve para limites imprecisos.",
       "B": "Correta. Modela categorias com fronteiras difusas, por graus de pertinência.",
       "C": "Regras se-então são comuns em sistemas fuzzy, mas não são o aspecto fundamental nem exigência absoluta.",
       "D": "Conjuntos crisp (clássicos) são justamente o que a lógica fuzzy generaliza.",
       "E": "As funções de pertinência podem ser triangulares, trapezoidais, gaussianas e outras, não só lineares."},
      "Lógica fuzzy: conjuntos difusos e graus de pertinência"),

    q(56, ES, "Tabela hash: colisão e sobrescrita",
      "Considere o seguinte código em uma linguagem de programação hipotética que possui função de hashing.\n\n// Linguagem Hipotética (exemplo de hashing)\nclass TabelaHash {\n  constructor(size) {\n    this.size = size;\n    this.table = new Array(size);\n  }\n  hash(key) {\n    return key % this.size;\n  }\n  inserir(key, value) {\n    const index = this.hash(key);\n    this.table[index] = value;\n  }\n  buscar(key) {\n    const index = this.hash(key);\n    return this.table[index];\n  }\n}\nconst hashTable = new TabelaHash(10);\nhashTable.inserir(15, \"valor1\");\nhashTable.inserir(25, \"valor2\");\nconsole.log(hashTable.buscar(15));  // Saída 1\nconsole.log(hashTable.buscar(25));  // Saída 2\nconsole.log(hashTable.buscar(35));  // Saída 3\n\nConsiderando-se esse código, sobre o hashing, verifica-se que a(o)",
      {"A": "função de hash é responsável por transformar chaves distintas em índices distintos.",
       "B": "função de hash garante que todas as chaves serão distribuídas uniformemente na tabela de hash.",
       "C": "tabela de hash pode usar qualquer função de hash, independentemente do tamanho da tabela.",
       "D": "tabela de hash poderá sobrescrever o valor existente com o novo valor se duas chaves tiverem o mesmo valor de hash.",
       "E": "valor da chave anterior será mantido na tabela de hash se duas chaves resultarem no mesmo índice após a aplicação da função de hash."},
      "D",
      "15 % 10 = 5 e 25 % 10 = 5: as duas chaves colidem no índice 5. Como o código não trata colisões, \"valor2\" sobrescreve \"valor1\". As três buscas (15, 25 e 35) devolvem \"valor2\".",
      {"A": "Chaves distintas podem gerar o mesmo índice (colisão), como 15 e 25.",
       "B": "A função key % 10 não garante distribuição uniforme; depende das chaves.",
       "C": "A função precisa ser compatível com o tamanho da tabela (aqui usa o módulo pelo tamanho).",
       "D": "Correta. Na colisão, a última inserção sobrescreve o valor anterior.",
       "E": "É o contrário: o valor anterior é perdido."},
      "Estruturas de dados: tabelas hash e tratamento de colisões"),

    q(59, ES, "Passagem de parâmetros por valor e por referência",
      "Considere o seguinte código em uma linguagem de programação hipotética, onde tipos escalares são passados por valor e tipos dinâmicos por referência:\n\ndef modify_value(x):\n    x = x + 10\n    return x\ndef modify_list(lst):\n    lst.append(10)\n    return lst\na = 5\nb = [5]\nmodify_value(a)\nmodify_list(b)\nprint(a)  # Saída 1\nprint(b)  # Saída 2\n\nConsiderando-se esse código e também a passagem de valores por referência e por valor, verifica-se que",
      {"A": "a é passado por valor, então a permanece 5, e b é passado por referência, então b se torna [5, 10].",
       "B": "a é passado por valor, então a permanece 5, e b é passado por valor, então b permanece [5].",
       "C": "a é passado por valor, então a se torna 15, e b é passado por referência, então b se torna [5, 10].",
       "D": "a é passado por referência, então a se torna 15, e b é passado por referência, então b se torna [5, 10].",
       "E": "a é passado por referência, então a se torna 15, e b é passado por valor, então b permanece [5]."},
      "A",
      "a é escalar (passado por valor): a função altera a cópia e o retorno é descartado, então a continua 5. b é lista (passada por referência): append altera o próprio objeto, que vira [5, 10].",
      {"A": "Correta. a fica 5; b vira [5, 10].",
       "B": "A lista é passada por referência, e o append a altera.",
       "C": "Passado por valor, a não muda; o retorno 15 não é atribuído a a.",
       "D": "a é escalar, passado por valor.",
       "E": "Inverte os modos de passagem."},
      "Linguagens de programação: passagem de parâmetros"),

    q(60, IA, "Redes neurais: função de ativação ReLU",
      "Uma rede neural é um programa de aprendizado de máquina que toma decisões utilizando processos que imitam a forma como os neurônios biológicos funcionam.\n\nCom relação ao funcionamento, à aplicação e à modelagem quando se utilizam redes neurais, verifica-se que",
      {"A": "as redes neurais profundas sempre convergem mais rapidamente do que redes neurais rasas devido à sua maior capacidade de modelagem.",
       "B": "as redes neurais não podem ser utilizadas para problemas de regressão; elas são exclusivamente usadas para problemas de classificação.",
       "C": "a função de ativação ReLU (Rectified Linear Unit) é preferida em redes neurais profundas porque ajuda a mitigar o problema do gradiente desaparecendo.",
       "D": "a regularização em redes neurais, como o dropout, é usada para aumentar o sobreajuste (overfitting) ao treinamento.",
       "E": "o treinamento de redes neurais é independente da função de ativação utilizada; qualquer função de ativação pode ser usada sem afetar o resultado."},
      "C",
      "A ReLU tem derivada 1 para entradas positivas, o que evita a saturação típica da sigmoide e da tangente hiperbólica e reduz o desaparecimento do gradiente em redes profundas.",
      {"A": "Redes profundas não convergem sempre mais rápido; costumam ser mais difíceis de treinar.",
       "B": "Redes neurais também resolvem regressão (saída linear).",
       "C": "Correta. ReLU mitiga o gradiente que desaparece.",
       "D": "Dropout e outras regularizações servem para reduzir o sobreajuste, não para aumentá-lo.",
       "E": "A função de ativação afeta muito o treinamento e o resultado."},
      "Aprendizado profundo: funções de ativação, gradiente e regularização"),

    q(61, BD, "Modelo relacional: chave primária e chave candidata",
      "Considere que uma tabela, definida segundo o modelo relacional de dados, possui dados de pessoas físicas (chave primária: CPF).\n\nPESSOA (CPF, nome, data-nascimento, email)\n\nO atributo RG (número do Registro Geral, principal documento de identificação de pessoas físicas no Brasil) precisa ser adicionado a essa tabela.\n\nDiante disso, uma vez adicionado o atributo RG, verifica-se que",
      {"A": "a chave primária da tabela passa a ser composta por CPF e RG.", "B": "a tabela passará a ter duas chaves primárias.",
       "C": "o atributo CPF continuará a ser a chave primária.", "D": "o atributo RG precisa ser necessariamente definido como chave estrangeira.",
       "E": "os domínios dos atributos CPF e RG precisam ser compatibilizados."},
      "C",
      "Acrescentar um atributo não altera a chave primária. O RG pode ser, no máximo, chave candidata (alternativa), mas CPF continua sendo a primária.",
      {"A": "CPF sozinho já identifica a pessoa; uma chave composta não seria mínima.",
       "B": "Uma tabela tem uma única chave primária; pode ter várias chaves candidatas.",
       "C": "Correta. CPF continua a ser a chave primária.",
       "D": "RG não referencia outra tabela; não precisa ser chave estrangeira.",
       "E": "CPF e RG são atributos distintos, sem exigência de domínio comum."},
      "Modelo relacional: chave primária, candidata e estrangeira"),

    q(62, BD, "Transações em SGBD: atomicidade",
      "Para um Sistema Gerenciador de Banco de Dados (SGBD), uma transação é um recurso que possui múltiplas finalidades no momento da execução de um conjunto de comandos (por exemplo, em SQL) pelo SGBD.\n\nDentre essas finalidades, verifica-se que uma transação",
      {"A": "realiza a transferência de recursos de uma conta SQL para outra.",
       "B": "permite agrupar vários comandos SQL de modo que ou todos são executados ou nenhum deles é executado.",
       "C": "coordena a troca de prioridades entre uma transação principal e outra secundária.",
       "D": "combina vários comandos SELECT da SQL em apenas um antes da sua execução.",
       "E": "atesta que nenhum dos comandos SQL informados foi executado anteriormente, no mesmo dia."},
      "B",
      "A transação é unidade lógica de trabalho com propriedades ACID; pela atomicidade, ou todos os comandos têm efeito (commit), ou nenhum (rollback).",
      {"A": "Transferência entre contas é exemplo de uso, não finalidade de uma transação.",
       "B": "Correta. Atomicidade: tudo ou nada.",
       "C": "Transação não troca prioridades entre transações.",
       "D": "Combinar consultas é tarefa do otimizador ou de operadores como UNION, não da transação.",
       "E": "A transação não verifica histórico de execução diária."},
      "Propriedades ACID das transações"),

    q(63, BD, "Modelo entidade-relacionamento: relacionamentos",
      "O Diagrama de Entidades e Relacionamentos (DER) é uma ferramenta bastante conhecida e útil para a modelagem conceitual dos dados que um determinado sistema de informação deve tratar.\n\nEm particular, os relacionamentos, representados por meio de losangos no DER, são utilizados para indicar que",
      {"A": "atributos de uma entidade têm uma relação mais forte entre si.", "B": "atributos devem ser usados para identificar uma instância de uma entidade.",
       "C": "dois, e apenas dois, relacionamentos estão relacionados entre si.", "D": "duas ou mais entidades estão relacionadas entre si.",
       "E": "entidades compartilham os mesmos atributos identificadores."},
      "D",
      "No DER, o losango representa um relacionamento: associação entre duas ou mais entidades (binário, ternário etc.), inclusive autorrelacionamento.",
      {"A": "Relação entre atributos não é representada por losango.",
       "B": "Atributos identificadores são a chave da entidade, não um relacionamento.",
       "C": "Relacionamentos ligam entidades, não outros relacionamentos.",
       "D": "Correta. Duas ou mais entidades relacionadas.",
       "E": "Entidades não compartilham identificadores por meio de relacionamento."},
      "Modelo entidade-relacionamento (Chen)"),

    q(64, BI, "Modelagem dimensional: tabela fato e dimensões",
      "Considere que um dos estados do Brasil resolveu executar obras de infraestrutura em um de seus principais rios. Esse rio percorre um trajeto desde a serra até o mar, passando por 15 municípios desse estado. Todo o percurso do rio foi segmentado em trechos que recebem as obras. Cada trecho pode ter uma ou mais obras, uma obra é realizada em apenas um trecho e em apenas um município. As obras em questão podem demorar de seis meses a dois anos. Mensalmente, todas as obras são avaliadas quanto ao seu valor executado (no mês) comparado ao respectivo valor orçado (para despesas no mesmo mês). Foram criadas quatro tabelas segundo o modelo relacional de dados (as chaves primárias estão sublinhadas no caderno; as chaves estrangeiras estão indicadas pelo sinal @ no início do nome do atributo):\n\nOBRA (ID-obra, @município, @trecho, @mês, valor-orçado, valor-executado)\nMUNICÍPIO (ID-município, nome, quantidade-habitantes, IDH)\nTRECHO (ID-trecho, extensão-em-km)\nTEMPO (ID-mês, mês-calendário, ano-calendário)\n\nConsidere ainda os domínios de alguns atributos:\nMUNICÍPIO.quantidade-habitantes [1.000,10.000.000]\nTRECHO.extensão-em-km [10,1.000]\nTEMPO.mês-calendário [1,12]\n\nPor fim, considere as seguintes dependências funcionais (em que a notação A -> B indica que A determina B):\nID-município -> quantidade-habitantes\nnome -> IDH\n\nO modelo de dados apresentado com quatro tabelas, que implementa um modelo dimensional,",
      {"A": "está incorreto pois OBRA.mês deveria apontar para TEMPO.mês-calendário.",
       "B": "não permite o drill down por município para os valores executado e orçado.",
       "C": "possui a tabela TRECHO que representa uma dimensão não aditiva.", "D": "possui uma tabela fato (OBRA).", "E": "é do tipo floco de neve."},
      "D",
      "OBRA guarda as medidas (valor orçado e executado) e as chaves das dimensões MUNICÍPIO, TRECHO e TEMPO: é a tabela fato de um esquema estrela.",
      {"A": "A chave estrangeira aponta para a chave primária da dimensão (ID-mês), não para mês-calendário.",
       "B": "Com a dimensão MUNICÍPIO ligada à fato, o drill down por município é possível.",
       "C": "\"Não aditiva\" qualifica medidas, não dimensões; TRECHO é dimensão comum.",
       "D": "Correta. OBRA é a tabela fato.",
       "E": "As dimensões ligam-se diretamente à fato, sem subdimensões normalizadas: é estrela, não floco de neve."},
      "Modelagem dimensional (Kimball): fatos, dimensões, estrela e floco de neve"),

    q(65, BI, "Modelagem dimensional: medidas aditivas e não aditivas",
      "Um dos indicadores mais utilizados para avaliação de políticas públicas em municípios brasileiros na área da saúde é a taxa de mortalidade infantil. Para essas políticas, também é importante acompanhar a quantidade de leitos hospitalares disponíveis. Considere três tabelas que representam um modelo dimensional:\n\nMUNICÍPIO (ID-município, @UF, @mês, taxa-mortalidade-infantil, qtd-leitos)\nTEMPO (ID-mês, mês-calendário, ano-calendário)\nESTADO (sigla, nome, região)\n\nEsse modelo dimensional permite apresentar de um estado da federação, em um dos meses cadastrados, a",
      {"A": "divisão da quantidade de leitos pela taxa de mortalidade infantil.", "B": "divisão da taxa de mortalidade infantil pela quantidade de leitos.",
       "C": "média da taxa de mortalidade infantil.", "D": "soma da taxa de mortalidade infantil.", "E": "soma da quantidade de leitos."},
      "E",
      "Quantidade de leitos é medida aditiva: somar os leitos dos municípios dá o total do estado. A taxa de mortalidade infantil é medida não aditiva: não se soma, e sua média simples entre municípios não dá a taxa do estado, porque ignora o número de nascidos vivos de cada um.",
      {"A": "Dividir leitos por taxa não produz indicador com sentido.",
       "B": "Dividir taxa por leitos também não tem sentido.",
       "C": "A média simples das taxas municipais não é a taxa estadual; seria preciso ponderar pelos nascidos vivos, dado que o modelo não tem.",
       "D": "Taxas não se somam: são medidas não aditivas.",
       "E": "Correta. Leitos são aditivos e podem ser somados por estado e mês."},
      "Modelagem dimensional: medidas aditivas, semiaditivas e não aditivas"),

    q(66, BI, "Data lake: metadados",
      "Um data lake é um repositório que pode armazenar grandes volumes de dados e de conjuntos de dados, sejam eles estruturados, semiestruturados ou não estruturados.\n\nUm dos aspectos-chave de um data lake são os seus metadados, que",
      {"A": "devem seguir o padrão American National Standards Institute (ANSI) já consagrado para metadados de data lakes.",
       "B": "descrevem completa e corretamente todos os dados persistidos.", "C": "precisam ser definidos antes da ingestão de dados.",
       "D": "podem ser consultados por meio do \"information schema\".", "E": "podem ser parcialmente descobertos de forma automática."},
      "E",
      "No data lake, os dados entram brutos (schema-on-read); ferramentas de catálogo descobrem parte dos metadados automaticamente (formato, esquema, perfil) e o restante é complementado por curadoria.",
      {"A": "Não existe padrão ANSI consagrado de metadados para data lakes.",
       "B": "Os metadados raramente são completos; a incompletude é risco típico (o \"pântano de dados\").",
       "C": "Exigir esquema antes da carga é próprio do data warehouse (schema-on-write).",
       "D": "Information schema é recurso de SGBD relacional, não do data lake em geral.",
       "E": "Correta. Parte dos metadados pode ser descoberta automaticamente."},
      "Data lake: schema-on-read, catálogo e descoberta de metadados"),

    q(67, GOVDADOS, "Governança de dados: monitoramento da qualidade",
      "Um dos aspectos que estão no escopo da governança de dados é a governança sobre a qualidade de dados.\n\nUma das características do monitoramento da qualidade dos dados utilizados por uma organização é que esse monitoramento",
      {"A": "ajuda na interoperabilidade de dados.",
       "B": "deve ser realizado apenas quando houver evidências de que alguma tomada de decisão com base em dados foi tomada incorretamente.",
       "C": "permite melhorar o controle do acesso aos dados.", "D": "pode ser realizado apenas a cada dez anos.",
       "E": "requer a produção de indicadores, de modo a orientar a definição e a implementação de ações corretivas."},
      "E",
      "Monitorar a qualidade é medir continuamente as dimensões de qualidade (completude, exatidão, consistência, atualidade) com indicadores, que orientam ações corretivas e de melhoria.",
      {"A": "Interoperabilidade é tema de integração e padrões, não característica do monitoramento de qualidade.",
       "B": "O monitoramento é contínuo e preventivo, não reação a erros já ocorridos.",
       "C": "Controle de acesso é tema de segurança de dados.",
       "D": "Monitoramento a cada dez anos não é monitoramento; deve ser contínuo.",
       "E": "Correta. Indicadores orientam ações corretivas."},
      "DAMA-DMBOK: gestão da qualidade de dados"),

    q(68, BD, "Especialização no modelo ER: total e sobreposta",
      "Considere um modelo conceitual representado por meio de um Diagrama de Entidades e Relacionamentos (DER) em que há uma entidade denominada PRÉDIO. Nesse contexto, um prédio pode ser de uso exclusivamente residencial, exclusivamente comercial, de uso misto (residencial e comercial), e apenas isso. No DER, a entidade PRÉDIO foi corretamente especializada em duas outras: RESIDENCIAL e COMERCIAL.\n\nSendo assim, nesse DER, as duas especializações são",
      {"A": "totais e sobrepostas", "B": "totais e parciais", "C": "totais e disjuntas", "D": "parciais e sobrepostas", "E": "parciais e disjuntas"},
      "A",
      "Total: todo prédio é residencial, comercial ou os dois (\"e apenas isso\"). Sobreposta: o prédio misto pertence às duas especializações ao mesmo tempo.",
      {"A": "Correta. Todo prédio está em ao menos uma especialização (total) e pode estar nas duas (sobreposta).",
       "B": "Total e parcial são opostos; não se combinam na mesma especialização.",
       "C": "Disjunta impediria o prédio misto, que é das duas categorias.",
       "D": "Parcial admitiria prédio sem nenhuma das duas categorias, o que o enunciado exclui.",
       "E": "Erra nos dois critérios."},
      "Modelo ER estendido: especialização total ou parcial, disjunta ou sobreposta"),

    q(70, BD, "SQL: restrição CHECK",
      "No momento da criação de uma tabela em um Sistema Gerenciador de Banco de Dados (SGBD), por meio do comando CREATE TABLE, definem-se regras para o controle de integridade e para a garantia de qualidade dos dados dessa tabela. Considere que W e Y são duas tabelas. A é um atributo de W, e B é um atributo de Y. Foi criada corretamente uma cláusula CHECK no atributo A.\n\nEssa cláusula permite verificar se o atributo A",
      {"A": "tem valor único em todas as linhas da tabela W.", "B": "tem valor maior ou igual a zero.",
       "C": "tem valor existente em uma ou mais linhas da tabela Y na coluna B.", "D": "inviabiliza o acesso a alguma linha da tabela Y.",
       "E": "está preenchido com algum valor ou não."},
      "B",
      "CHECK valida uma condição sobre o valor da coluna na própria linha, como A >= 0.",
      {"A": "Unicidade é garantida por UNIQUE ou PRIMARY KEY.",
       "B": "Correta. CHECK (A >= 0) é uso típico.",
       "C": "Existência do valor em outra tabela é garantida por FOREIGN KEY.",
       "D": "Restrições de integridade não controlam acesso a linhas.",
       "E": "Obrigatoriedade de valor é garantida por NOT NULL."},
      "SQL: restrições PRIMARY KEY, UNIQUE, NOT NULL, FOREIGN KEY e CHECK"),
]


def validar(item):
    letras = sorted(item["options"])
    assert letras == ["A", "B", "C", "D", "E"], f"{item['id']}: alternativas {letras}"
    assert item["correct"] in item["options"]
    assert sorted(item["option_explanations"]) == letras, f"{item['id']}: justificativas incompletas"
    assert item["option_explanations"][item["correct"]].startswith("Correta"), f"{item['id']}: justificativa do gabarito"
    for letra, texto in item["option_explanations"].items():
        if letra != item["correct"]:
            assert not texto.startswith("Correta"), f"{item['id']}: alternativa {letra} marcada como correta"


def conferir_gabarito_oficial():
    sys.path.insert(0, os.path.join(BASE, "dados", "cesgranrio_provas"))
    from analise_gabaritos_cesgranrio import segmentos_bndes
    segs, _ = segmentos_bndes()
    assert segs[3]["nome"].startswith("Prova 3")
    oficial = {36 + i: r for i, r in enumerate(segs[3]["respostas"])}
    for item in QUESTOES:
        n = int(item["id"].rsplit("_", 1)[1])
        assert oficial[n] == item["correct"], f"{item['id']}: {item['correct']} x oficial {oficial[n]}"


def main():
    with open(ARQ, encoding="utf-8") as f:
        banco = json.load(f)
    backup = os.path.join(BASE, f"questions.backup_{date.today():%Y%m%d}_antes_lote_b5b.json")
    if not os.path.exists(backup):
        shutil.copyfile(ARQ, backup)
    for item in QUESTOES:
        validar(item)
    conferir_gabarito_oficial()
    ids = [i["id"] for i in QUESTOES]
    assert len(ids) == len(set(ids))
    restantes = [x for x in banco if not str(x.get("id", "")).startswith(PREFIXO)]
    banco_novo = restantes + QUESTOES
    with open(ARQ, "w", encoding="utf-8") as f:
        json.dump(banco_novo, f, ensure_ascii=False, indent=2)
    print(f"Lote B5b (Desenvolvimento, BNDES 2024): {len(QUESTOES)} questões (banco: {len(restantes)} -> {len(banco_novo)})")
    print(f"Backup: {os.path.basename(backup)}")


if __name__ == "__main__":
    main()
