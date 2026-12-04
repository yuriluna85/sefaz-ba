# Auditoria 34: Infraestrutura de TI, Datacenter, Nuvem e DevOps no padrão Cesgranrio

Data: 03/12/2026. Fase E do `PLANO_MODO_CESGRANRIO.md` (E11). Script: `dados/auditoria_apostilas/aplicar_34_infraestrutura_cesgranrio.py` (idempotente). Backup: `apostilas_conteudo.backup_20261203_antes_infraestrutura.json`.

## Base de questões reais

No banco já havia 4 questões reais ligadas ao tema: BNDES 2024, Desenvolvimento, 41 (conteinerização e orquestração) e 53 (DRaaS); BNDES 2024, Cibersegurança, 61 (opções de montagem do /tmp, CIS RHEL 9) e 63 (tamanho de senha, CIS Windows Server 2019). A matriz do edital associa sistemas operacionais a esta apostila, que não tinha a teoria. Por isso foi aberto o lote B7 (`importar_cesgranrio_lote_b7_sistemas_operacionais.py`), com 3 questões do CNU 2024, bloco 2, tarde, gabarito 1:

| ID | Tema | Gabarito oficial |
|---|---|---|
| cesg_b7_cnu2024_b2_24 | Threads compartilham espaço de endereçamento | E |
| cesg_b7_cnu2024_b2_27 | Não preemptivo: sai só por espera ou término | E |
| cesg_b7_cnu2024_b2_28 | Alocação encadeada sem FAT: acesso ineficiente | D |

Gabarito conferido contra `cnu2024_cadernos_unicos.json`; bloco 2 da tarde sem anulação. Banco: de 574 para 577 questões; reais da Cesgranrio, de 172 para 175. Testes do simulado passaram.

## Correções

1. Seção 3: MTBF é de "sistema reparável"; o texto dizia "sistema operacional reparável". Percentual escrito por extenso trocado por 99,999%, com a nota sobre a variante A = MTTF / (MTTF + MTTR).
2. Seção 1: a TIA-942 usa Rated 1 a 4 desde 2014; Tier I a IV é do Uptime Institute.
3. Seção 15: hard e soft zoning referem-se à forma de imposição, não ao critério (porta ou WWN).
4. Seção 9: o GitLab Runner executa jobs com vários executores (shell, Docker, Kubernetes), não só em contêiner Docker.
5. Seção 2: RAID 10 com mínimo de 4 discos e tolerância de uma falha por par; capacidade útil de cada nível.
6. Seções 3 e 5: dois títulos de dica citavam a FGV como origem do conteúdo.
7. Grafias: Elasticsearch e Red Hat OpenShift.
8. Seção 17: ponto de exclamação retirado de dica.

## Acréscimos

- Conteinerização x orquestração, Podman, OCI, containerd e CRI-O (seção 7).
- etcd com consenso Raft e número ímpar de nós (seção 8).
- Terraform e estilos declarativo e imperativo (seção 9).
- Hardening do Linux: nodev, nosuid e noexec no /tmp (seção 11).
- Hardening do Windows Server: senha de 14 ou mais caracteres e PSO (seção 12).
- DRaaS, BaaS e sites quente, morno e frio (seção 14).
- KVM como classificação não unânime (dica da seção 6).
- Seção nova 18: fundamentos de sistemas operacionais (processos, threads, escalonamento com exemplo numérico, sincronização e impasse, memória, alocação em disco, E/S).
- Seção nova 19: como a Cesgranrio cobra, com os 7 IDs reais.
- Referências passam a 20.

## Resultado

20 seções (eram 18). Texto de 4.500 para 6.300 palavras; PDF regenerado com 24 páginas (`Concurso SEFAZ/Apostila_Infraestrutura_Cloud_DevOps.pdf`). As demais 20 apostilas ficaram idênticas ao backup; nenhuma palavra desacentuada no PDF. Exemplo de escalonamento e capacidades de RAID conferidos à mão.

Observação: nove apostilas (Direito Constitucional, Direito Tributário, Igualdade Racial e de Gênero, Legislação da BA, Direito Administrativo, Português, Finanças Públicas, Contabilidade e Carreira) não têm seção de Referências desde antes da Fase E; a conferência de 02/12 considerou só as que tinham. Três delas (Direito Constitucional, Direito Tributário e Finanças Públicas) ainda terminam com "Armadilhas da FGV e CEBRASPE", porque ainda não passaram pela Fase E.

## A conferir

- Revisão vigente da ANSI/TIA-942 e valores da NBR 15247 por classe (já marcados).
- Versões mais novas dos CIS Benchmarks podem mudar os números.
- Reserva do CNU 2024, bloco 2, Eixo 3: segurança 22 e 23; COBIT 30.
