# ArchivIA

## ArchivIA V2 — Biblioteca Digital Universal (Beta 1)

Esta branch `develop/v2.0.0` é independente da V1 preservada em
`release/v1.0.0`. No canto inferior direito da interface aparece
**V2 · Beta 1**.

O organizador supervisionado agora aceita todas as nove categorias:
**Imagens, Vídeos, Áudios, Documentos, Planilhas, Apresentações,
Compactados, Código-fonte e Outros arquivos**. É possível analisar apenas
a pasta de origem ou incluir as subpastas. A organização continua feita
**uma categoria por vez**, com prévia, confirmação, proteção contra
sobrescrita e validação SHA-256.

A classificação é por extensão; **Outros arquivos** inclui também
extensões não mapeadas e arquivos sem extensão. Confira a lista antes
de mover arquivos potencialmente importantes, como executáveis ou
configurações de programas.

Para instalar e executar a V2 no Windows, entre na pasta clonada,
ative `.venv` e use `python -m pip install -e ".[gui]"` e
`archivia-gui`. Detalhes e homologação:
[ArchivIA V2 — Biblioteca Digital Universal](docs/V2_UNIVERSAL_LIBRARY.md).

---


Bibliotecário digital local em Python, planejado para catalogar, classificar, renomear e organizar arquivos com apoio do Ollama.

## Preparação da V2 Beta 1 — 14/12/2026

Versão candidata `2.0.0b1`: mantém a interface Qt Widgets e o motor C++ homologado anteriormente. Diagnósticos fotométricos permanecem somente para análise; o refinamento seletivo do perfil completo foi retirado após não demonstrar ganho suficiente. Consulte [notas da beta](docs/V2_BETA1.md) e [arquivo histórico](docs/archive/README.md). A V3 será desenvolvida separadamente, com QML.

## Atualização V2 — 09/12/2026

A base de desenvolvimento é `develop/v2.0.0`, com a cadeia de mídias e restauração consolidada pelo PR #14. A V1 permanece separada. O Explorador oferece miniaturas de imagens, vídeo e áudio e player local com autoplay opcional; o editor fotográfico usa prévia, máscaras, histórico e exportação separada. O motor CPU opcional C++17/pybind11 acelera a restauração regional; veja [Motor nativo e homologação](docs/NATIVE_ENGINE.md), [Restauração](docs/RESTORATION.md) e [Mapa estrutural](docs/code-map/INDEX.md). Os registros antigos abaixo descrevem etapas históricas, não o estado integral da V2 atual.

## Estado do projeto

**Novo fluxo em homologação:** na GUI, selecionar uma pasta na aba Inventário e perguntar ao agente inicia inventário e catálogo SQLite temporários automaticamente, sem exigir o botão Salvar inventário. O banco histórico existente permanece opcional no fluxo manual de testes. Uma nova pergunta reexamina a pasta; nenhuma mídia é alterada.


**Etapa experimental do agente Ollama: ferramentas de consulta e simulação sobre o motor Python.** A integração local com `qwen3:8b-q4_K_M` já foi validada. Nenhuma operação de renomeação, movimentação ou exclusão foi implementada.

### Princípios

- Python e biblioteca padrão nesta primeira etapa; nenhuma dependência de nuvem.
- Operações que alteram arquivos somente em etapas futuras, com prévia e aprovação.
- A varredura examina nomes e metadados dos arquivos, incluindo documentos, compactados e código; **não abre conteúdo nem arquivos ZIP**.
- Links simbólicos não são percorridos; falhas de acesso são reportadas, não escondidas.
- O inventário é emitido no terminal; o comando separado `catalogar` grava somente no SQLite local.

## Executar

Requer Python 3.10 ou superior. Na raiz do repositório:

```bash
python -m pip install -e .
python -m archivia inventario "D:\\Minhas Midias"
```

Alternativamente, sem instalação, caso a pasta `src` esteja no `PYTHONPATH`:

```bash
PYTHONPATH=src python -m archivia inventario "/caminho/das/midias"
```

Para instalar em modo de desenvolvimento:

```bash
python -m pip install -e .
archivia inventario "/caminho/das/midias"
```

Para executar os testes:

```bash
python -m unittest discover -s tests -v
```

## Documentação para manutenção e retomada

- [Arquitetura e segurança](docs/ARCHITECTURE.md)
- [Categorias e inventário universal](docs/INVENTORY.md)
- [Agente Ollama: protocolo e limitações](docs/AGENT.md)
- [Edições planejadas: Standard e duas Lite](docs/EDITIONS.md)
- [Estado atual e próximos passos](docs/STATUS.md)
- [Escopo mínimo e regras contra excesso de funcionalidades](docs/SCOPE.md)
- [Interface gráfica Standard](docs/GUI.md)
- [Política de testes e mocks](tests/README.md)

## Primeira interface gráfica Standard

Instalação opcional no Windows: `python -m pip install -e ".[gui]"`. Abrir com `archivia-gui`. A janela inicial permite consultar resumo SQLite e conversar com o Ollama; não move arquivos. Consulte [GUI.md](docs/GUI.md).

## Catalogar pela GUI (confirmação necessária)

Após **Examinar pasta — prévia**, o botão **Salvar inventário no catálogo SQLite...** fica disponível se a leitura não tiver erros. Uma caixa de diálogo solicita confirmação; o motor reexamina a pasta e só grava um novo snapshot se o conteúdo listado e os metadados ainda coincidirem com a prévia. A gravação altera apenas o banco SQLite; nenhum arquivo da pasta é modificado. Um inventário antigo permanece disponível no histórico, embora a interface liste somente o último snapshot. Consulte [GUI.md](docs/GUI.md) e [INVENTORY.md](docs/INVENTORY.md).

## Comparação SHA-256 de arquivos duplicados

Na aba **Organização → Duplicatas (SHA-256)**, o ArchivIA compara conteúdo de arquivos de um snapshot em modo somente leitura, com amostra e limites de leitura. Para homologação, há um cenário sintético em `tests/fixtures/sha256_demo`. Hash igual comprova bytes iguais apenas nos arquivos realmente comparados; não é uma análise completa do disco. Consulte [GUI.md](docs/GUI.md) e [ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Simulação cronológica pelo agente local

A ferramenta Ollama `simular_organizacao_por_data` pode apresentar propostas de organização `AAAA/MM` sem alterar mídia ou criar pastas. É necessário informar categoria e destino-base existente; a seleção de histórico da GUI não é transmitida automaticamente ao agente. A função permanece `executable=false` e limitada a 50 itens por chamada. Consulte [AGENT.md](docs/AGENT.md).

## Busca em linguagem natural com Ollama

A ferramenta `buscar_arquivos_catalogo` permite que um modelo compatível com tool calling procure arquivos pelo nome/caminho, extensão e categoria no SQLite. Cada consulta devolve até 20 linhas e não altera o disco. Na interface, experimente: `Procure no catálogo arquivos com backup no caminho e mostre cinco exemplos.` Consulte [AGENT.md](docs/AGENT.md) para limites e verificação de `tools_used`.

## Agente Ollama local (experimental)

O agente utiliza apenas ferramentas autorizadas: `resumo_catalogo` e `simular_movimentacao`. Não pode mover, renomear ou apagar arquivos.

```bash
python -m archivia agente "Quantas imagens há no catálogo?" --modelo "qwen3:8b-q4_K_M"
```

É necessário que o Ollama local esteja ativo e que o nome do modelo corresponda ao retornado por `ollama list`. O suporte a tool calling varia por modelo. Primeiro execute os testes automatizados. Para detalhes e limites de segurança, leia [AGENT.md](docs/AGENT.md).

## Planejador em modo simulação

O comando `planejar` oferece apenas uma prévia, **sem mover ou alterar arquivos**. Ele lê o último snapshot SQLite e exige um diretório de destino existente. Para testes, utilize pastas dentro de `tests/fixtures/manual/`.

```bash
python -m archivia planejar --categoria imagem --destino "D:/PROJETOS/archivia/tests/fixtures/manual/destino"
```

A saída JSON é exibida no terminal, **não** é salva como arquivo. Operações são apenas propostas ou bloqueadas. Não existe executor. Um plano não é autorização para movimentar mídias. A operação inicial é limitada a 100 propostas e agora consulta apenas uma página SQLite. A amostra **não verifica conflitos entre páginas diferentes** e não é autorização para executar; consulte `docs/ARCHITECTURE.md`.

## Resumo compacto do catálogo

O comando padrão para obter totais sem listar todas as mídias:

```bash
python -m archivia resumo
```

Usa consulta agregada no SQLite em modo somente leitura, recuperando somente o último snapshot. Exibe contagens por categoria, bytes e data da última catalogação. Não produz arquivo JSON no disco nem varre mídias. O resultado no terminal ainda é JSON pequeno, para permitir integração futura com interface gráfica.

## Configurações de data

Na aba **Configurações**, selecione a apresentação de datas **Brasileiro (DD/MM/AAAA)**, **Internacional (AAAA-MM-DD)** ou **Norte-americano (MM/DD/AAAA)**. A preferência é persistida localmente e aplica-se à pesquisa por período e à coluna de modificação da Biblioteca, sem alterar datas no SQLite. Ver [GUI.md](docs/GUI.md).

## Consulta por data e pelo nome do arquivo

A busca da Biblioteca permite distinguir **somente o nome-base** do **caminho completo**, filtrar por intervalo de modificação `AAAA-MM-DD` e ordenar **Mais recentes** ou **Mais antigos**. Essas ações não modificam o disco: não há função para mover arquivos por ano/mês nesta versão. Consulte [GUI.md](docs/GUI.md) e [AGENT.md](docs/AGENT.md).

## Busca no catálogo pela interface

Em **Biblioteca catalogada**, use **Nome/caminho** para encontrar arquivos por trecho do caminho, **Extensão** para filtrar `pdf`, `jpg`, etc., e combine com categoria e snapshot histórico. Pressione Enter ou **Listar catálogo**. O resultado usa paginação SQLite e não examina novamente os arquivos do disco; consulte [GUI.md](docs/GUI.md).

## Resumo por origem na interface

A seção **Origens catalogadas** mostra somente o snapshot mais recente de cada diretório catalogado, evitando somar repetidamente a mesma pasta por causa do histórico. Clique em **Atualizar origens**. Pastas sobrepostas ainda podem duplicar arquivos entre origens diferentes, como documentado em [GUI.md](docs/GUI.md).

## Histórico de inventários na GUI

Em **Biblioteca catalogada**, clique **Atualizar histórico** e selecione um snapshot anterior, por exemplo #1 (teste) ou #2 (`IW8 CONSTRUMAQ`). A listagem paginada consulta apenas aquele snapshot, sem varrer discos nem modificar o banco. O resumo superior e as ferramentas do agente continuam usando o snapshot mais recente nesta etapa. Consulte [GUI.md](docs/GUI.md).

## Consultar o catálogo

Depois de catalogar, consulte o último snapshot com um comando exclusivo de leitura:

```bash
python -m archivia consultar
python -m archivia consultar --categoria imagem
```

O comando `consultar` abre o SQLite em modo somente leitura (`mode=ro`), sem criar tabelas nem modificar dados. O filtro `--categoria` aceita `imagem`, `video` ou `audio`. Apenas o inventário mais recente é retornado; snapshots anteriores permanecem preservados no banco. Uma origem não é varrida novamente durante a consulta. Snapshots antigos permanecem com as categorias que estavam disponíveis quando foram gravados.

## Política de testes e mocks

Todos os testes automatizados, testes manuais, fixtures e mocks vivem em `tests/`. Os bancos e arquivos temporários usados por testes automatizados ficam em `tests/.runtime/` e são limpos após cada caso. A pasta antiga `teste-midias/` na raiz é legado de teste manual e **não deve ser apagada automaticamente**. Para futuros testes manuais, use `tests/fixtures/manual/`.

Detalhes: [tests/README.md](tests/README.md). Marcadores `TEST-ONLY` e `MOCK-ONLY` indicam componentes de teste; código de produção não deve importar esses componentes.

## Catálogo SQLite local

Após atualizar o código (`git pull`), execute na raiz do projeto:

```bash
python -m archivia catalogar "D:/PROJETOS/archivia/tests/fixtures/manual"
```

O arquivo será criado automaticamente em `D:/PROJETOS/archivia/data/catalogo.sqlite3`. O caminho pode ser alterado com `--banco`, caso necessário. A pasta `data/` é ignorada pelo Git: **não publique o banco**, pois contém caminhos e nomes dos arquivos.

Cada execução grava um novo snapshot identificado por `scan_id`; não remove registros de inventários anteriores. Se houver erros na varredura, nenhum snapshot é gravado. O catálogo guarda apenas metadados, e **não renomeia, altera, abre ou movimenta as mídias**. É necessário ter permissão de escrita apenas na pasta do banco. A integração Ollama está disponível somente nos comandos de agente autorizados; o inventário e catálogo não dependem dela.

### Saída

Um objeto JSON em UTF-8, contendo `root`, `files`, `summary` e `errors`. A lista inclui todos os arquivos regulares: imagem, vídeo, áudio, documento, planilha, apresentação, compactado, código e outros. Tipos desconhecidos entram como `outro`. Arquivos e diretórios simbólicos são ignorados. Arquivos ocultos não são excluídos automaticamente.

Os metadados incluem caminho relativo, categoria baseada **somente na extensão**, extensão, tamanho em bytes e instante de modificação (UTC). Essa categorização inicial não é classificação semântica.

### Limitações desta etapa

- Inventários grandes são mantidos na memória antes de imprimir o JSON.
- O inventário pode mudar durante uma varredura; não é um snapshot atômico.
- Permissões do sistema operacional são respeitadas: leia somente diretórios de sua confiança.
- A comparação SHA-256 já existe (amostra e seleção global). **Reconhecimento visual de conteúdo** ainda não foi implementado.

## Próximas etapas planejadas

1. Homologar a proposta de consolidação de arquivos de subpastas em um destino único, ainda em simulação.
2. Especificar planejamento completo de milhares de itens e revisão dos conflitos entre páginas.
3. Integrar uma experiência simples de escolha de pasta, categoria, comando e prévia, mantendo detalhes técnicos em Avançado.
4. Projetar, auditar e testar executor separado e recuperável antes de qualquer movimentação real; classificação visual/semântica requer planejamento próprio.

O estado atualizado e os limites vigentes estão em [STATUS.md](docs/STATUS.md) e [SCOPE.md](docs/SCOPE.md).
