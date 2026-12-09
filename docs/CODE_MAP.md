# Mapa estrutural do ArchivIA

## Finalidade

Trail-Code (Graft) 0.30.5 extrai símbolos e relacionamentos estáticos. O exportador Python publica cartões e índices por arquivo em `docs/code-map/` para consulta remota via GitHub, sem Codex, Ollama ou API de IA. Não é uma dependência de execução do ArchivIA.

## Consulta por agentes

Siga [AGENTS.md](../AGENTS.md). Leia SOURCE_COMMIT.txt e compare os blobs relevantes com a revisão atual; use INDEX.md para localizar módulos, os cartões em src/, tests/ e scripts/ para assinaturas, e dependencies/<caminho-do-fonte>.md para chamadas e relações. Leia as linhas necessárias do código real. wiring.json é referência integral, não leitura padrão. Relações inferidas, importações não resolvidas e chamadas dinâmicas exigem confirmação; ausência de relação não prova ausência de dependência. Relações internas aparecem nas seções de entrada e saída.

## Geração local (Windows/Git Bash)

Pré-requisitos: Git, Python 3.12 e Trail-Code 0.30.5 no PATH. O ambiente portátil homologado usa Node 22 e o prefixo npm isolado em D:/Ferramentas/Graft. Em uma nova sessão:

```bash
export PATH="/d/Ferramentas/Graft/node:/d/Ferramentas/Graft/trail-code:$PATH"
export DO_NOT_TRACK=1
cd /d/PROJETOS/archivia_v2
trail --version
python scripts/export_code_map.py
```

Em outro ambiente, instale `npm install --global @trailhq/trail-code@0.30.5` em um prefixo de desenvolvimento adequado. Não instale no ambiente de produção do aplicativo.

O exportador exige código sem alterações locais, aceita o .ignore nativo específico do Trail e substitui somente o diretório identificado pelo marcador .archivia-code-map. O cache graft/ permanece local; o Trail pode acrescentar regras ao .gitignore. Não versione cache, arquivos pessoais, inventários ou bancos. Revise os mapas e o escopo do diff antes de qualquer commit manual. Se a automação estiver ativa, prefira deixá-la publicar para evitar concorrência.

## Automação

[Workflow de geração](../.github/workflows/code-map.yml): limitado à branch feat/v2-lama-provider-2026-12-02. Pushes em src/, tests/, scripts/, pyproject.toml e no próprio workflow disparam a geração; execução manual disponível conforme regras do GitHub Actions. O job generate possui acesso de leitura e entrega um patch; publish aplica somente docs/code-map/ e publica com GITHUB_TOKEN de escrita. Push normal, sem force, concorrência por branch e exclusão de commits apenas de mapas dos gatilhos evitam sobrescrita e ciclos. A primeira execução #1 ([registro](https://github.com/Kameloth2004/archivia/actions/runs/47453754646)) concluiu ambos os jobs e publicou seis arquivos exclusivamente nesse diretório.

Se falhar, confira os logs dos jobs, permissões Actions, disponibilidade npm e divergência do HEAD. Não force o push. Se necessário, execute novamente sobre o HEAD atual. Após alterações remotas, sincronize com git pull --ff-only; não faça merge de branches sem autorização. Para expandir a outras branches, revise explicitamente os gatilhos, condições e destino do push.

## Benchmark

```bash
python scripts/benchmark_code_map.py
```

A opção --tokens exige tiktoken 0.12.0 e a tabela o200k_base (primeiro uso pode baixar a tabela pública). Use ambiente virtual separado ou o [workflow de benchmark](../.github/workflows/code-map-benchmark.yml), sem dependência adicional no ArchivIA:

```bash
python scripts/benchmark_code_map.py --tokens
```

O workflow tem permissão somente de leitura, registra o JSON nos logs, no resumo e em artefato por 30 dias. Dispara na alteração do próprio workflow ou manualmente quando disponível. Não altera o código nem publica mapas.

Comparação fixa: dois arquivos completos versus SOURCE_COMMIT.txt, índice de dependências específico, cartão nativo e dois intervalos do código. O harness usa wiring.json para localizar os intervalos; o grafo integral não entra no volume simulado de leitura do agente. O script recusa divergência dos dois arquivos medidos entre HEAD e a origem do mapa. Os módulos são previamente conhecidos; a descoberta geral, verificação de hashes, mensagens de ferramentas, raciocínio, respostas, testes e edições não são contabilizados. Tokenização o200k_base é uma referência, não necessariamente a codificação interna do ChatGPT.

Medição inicial (origem dcd5fba44c1bba23e29870f70edf25a4ff4a52ec):

| Caso | Bytes sem mapa | Bytes com mapa | Redução |
|---|---:|---:|---:|
| Harmonização | 113339 | 6731 | 94,06% |
| Seleção por cor | 111306 | 9352 | 91,60% |
| Composição LaMa | 112134 | 7949 | 92,91% |

Média aritmética das reduções: 92,86%. Não representa economia total de tokens ou tempo nem garante a mesma redução em outras tarefas. Consulte o relatório do workflow para os valores tokenizados e a revisão correspondente.

### Resultado tokenizado homologado

Execução [#1 do benchmark](https://github.com/Kameloth2004/archivia/actions/runs/47454344556), concluída com sucesso em 04/12/2026 (horário de Brasília). Origem do mapa: 9a76c02dd661cd4cf0a5cb3109541465d1ed2e84. Tokenizer tiktoken 0.12.0 / o200k_base.

| Caso | Tokens sem mapa | Tokens com mapa | Redução |
|---|---:|---:|---:|
| Harmonização | 25563 | 1776 | 93,05% |
| Seleção por cor | 25056 | 2343 | 90,65% |
| Composição LaMa | 25274 | 2115 | 91,63% |
| Total | 75893 | 6234 | 91,79% |

Diferença: 69659 tokens; razão de volume aproximadamente 12,17:1. Bytes medidos pelo workflow coincidiram com a medição inicial. Resultados extraídos dos logs do job 145463875377, não estimados. O JSON original foi publicado como artefato temporário e esta tabela preserva os valores permanentemente. As limitações metodológicas acima continuam válidas.
