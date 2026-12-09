# ArchivIA V2 — Biblioteca Digital Universal

## Atualização de mídias e restauração — 09/12/2026

PR #14 incorporou miniaturas AVIF/JFIF, vídeo e áudio, player unificado e autoplay opcional; também editor fotográfico e motores locais. PR #15 acrescenta Wave Batch à restauração regional. Consulte [RESTORATION.md](RESTORATION.md) e [NATIVE_ENGINE.md](NATIVE_ENGINE.md). A V2 usa develop/v2.0.0 como base de integração; os relatos abaixo são históricos.


Branch exclusiva de desenvolvimento: `develop/v2.0.0`.
Versão inicial: `2.0.0.dev0`.

A linha estável V1 permanece preservada em `release/v1.0.0`; a `main` não deve
receber mudanças da V2 antes da homologação.

## Visualizador ampliado — primeira versão somente leitura

No **Biblioteca → Explorador**, o botão **Ampliar arquivo** e o duplo
clique sobre um **arquivo** abrem um diálogo modal em tela cheia.
O botão **X** no canto superior direito e a tecla **Esc** fecham
o diálogo e devolvem o usuário à mesma pasta, seleção e rolagem.
Duplo clique em pasta mantém a navegação normal do Explorador.

- Para imagens suportadas por QImageReader: visualização em fundo
  escuro, **Ajustar à tela**, **1:1**, zoom de lupa **+ / −**,
  zoom pela roda do mouse e arraste para deslocar a imagem.
- **Anterior / Próximo** e teclas **← / →** percorrem arquivos da
  mesma listagem do Explorador, ignorando subpastas. O contador indica
  a posição na sequência exibida; ao alcançar o final de um lote,
  **Próximo** pode carregar o lote seguinte, sem varredura automática
  de todo o disco.
- A troca de arquivo redefine o zoom, atualiza título e propriedades,
  descarta respostas assíncronas antigas e limpa os metadados exibidos.
  A verificação de metadados continua exclusivamente por clique.
  Fechar por **X/Esc** preserva a pasta e a seleção do Explorador.
- O painel lateral apresenta propriedades comuns e o botão
  **Verificar metadados**, que continua **explícito**, nunca disparado
  automaticamente pela abertura do visualizador. **Editar metadados**
  permanece desabilitado.
- Outros arquivos regulares podem abrir o mesmo visualizador, mas
  o painel central mostra uma mensagem de formato ainda não suportado;
  dados básicos e o comando de metadados permanecem acessíveis.
  Não se abre o arquivo no programa externo associado.
- A decodificação ampliada ocorre em tarefa separada com limites
  de 80 MiB no arquivo, 100 milhões de pixels de origem e imagem
  de visualização limitada ao lado máximo de 4096 px. O zoom não
  reabre o original nem remove esses limites.
- A leitura valida que o item é arquivo regular, não é symlink/junction,
  está dentro da pasta ativa e não foi modificado desde a listagem.
  O diálogo descarta respostas de tarefas após ser fechado.
- Nenhuma função do visualizador executa, move, renomeia ou grava
  arquivos; nenhuma leitura automática de conteúdo de documentos
  nem envio a Ollama foi introduzido.

O visualizador é implementado em `gui_viewer.py`, separado do
Explorador, para viabilizar futuras prévias de PDF, áudio, vídeo e
outros formatos sem ampliar os mecanismos de movimentação.

## Explorador Visual — primeira versão somente leitura

A Biblioteca agora abre na subaba **Explorador** (índice 0). As
subabas anteriores continuam disponíveis: **Acervo** (índice 1),
**Inventário** (índice 2) e **Visão geral** (índice 3). Os atalhos
existentes de catalogação e Documentos foram ajustados para os novos
índices, sem mudar os comandos de backend.

O explorador utiliza a **pasta ativa da sessão** e oferece:

- Árvore de diretórios, limitada ao caminho de origem selecionado.
- Grade de ícones e miniaturas reais de imagens JPEG, PNG, WebP,
  BMP, GIF, TIFF e AVIF quando suportadas pelos codecs locais do Qt.
- Modo lista, navegação por duplo clique somente em pastas,
  botão **Subir**, atualização manual e painel de propriedades.
- Listagem progressiva de até 120 entradas por lote com botão
  **Carregar mais**, sem percorrer a árvore inteira de uma vez.
- Miniaturas sob demanda para os itens visíveis, com duas tarefas
  simultâneas no máximo; cache de até 128 ícones em RAM, descartado
  ao trocar a pasta ativa.
- Limites iniciais de 40 MiB por imagem e 32 milhões de pixels
  informados pelo decodificador. Imagens incompatíveis permanecem
  com o ícone normal do arquivo.
- Bloqueio de diretórios fora da pasta ativa e de links simbólicos/
  junctions no caminho. Nenhum duplo clique executa arquivos.

A primeira etapa **não** cria miniaturas em disco, não utiliza IA,
não lê conteúdo de documentos, não grava novos snapshots SQLite
e não executa operações de mover/renomear/copiar/excluir.
**Correção de miniaturas reais:** a comunicação entre a tarefa de
decodificação e a janela Qt preserva o timestamp `st_mtime_ns` como
inteiro Python, sem o limite de 32 bits de `Signal(int)`. Um teste
de regressão gera um PNG real dentro de `tests/.runtime`, decodifica-o
e valida sua aplicação ao item visual. Nenhum arquivo pessoal é usado.

**Correção visual após Carregar mais:** o Explorer força o recálculo
da disposição dos itens ao terminar de inserir um lote e agrupa
as repinturas da área visível em uma única atualização de viewport
após a substituição dos ícones pelas miniaturas. Isso evita resíduos
visuais do ícone genérico sem precisar movimentar a barra vertical.
A leitura progressiva, o cache e os limites de decodificação permanecem
inalterados.

Miniaturas e propriedades refletem o estado acessível no momento
da navegação; alterações externas exigem **Atualizar**.

O painel de propriedades contém nome, caminho, extensão, tamanho
e data da última modificação. A extração de EXIF e de outros
metadados internos é uma etapa separada.

## EXIF interpretado sem duplicação de blocos binários

As imagens JPEG podem conter um pacote EXIF binário original de dezenas de
milhares de bytes, além dos campos já interpretados pelo Pillow. O
ArchivIA não deve exibir esse pacote como um longo `exif: hex: ...`
dentro de **Informações internas da imagem** se os dados já estão
representados em **EXIF** e seus IFDs.

O relatório principal apresenta apenas um resumo do bloco original
(nome e tamanho em bytes) e as tags interpretadas, sem eliminar tags
por critério de privacidade. O conteúdo binário completo é preservado
na leitura e apresentado em hexadecimal com deslocamentos de 16 bytes
por linha no botão **Ver dados brutos**, acionado pelo usuário.
A visualização bruta possui um limite técnico de 2 MiB por seção,
explicitamente informado caso seja atingido. A exibição não modifica
os arquivos.

Versões como `ExifVersion` e `FlashPixVersion`, armazenadas como
bytes ASCII, são decodificadas como texto quando válidas (por exemplo,
`0230`). Bytes não textuais de outras tags permanecem em sua forma
original, acessíveis à análise técnica.

## XMP/XML interpretado e conteúdo bruto sob demanda

O leitor local diferencia **metadados interpretados** e **dados brutos**.
Quando Pillow encontra um pacote XMP/XML no cabeçalho da imagem
(`xmp` ou `XML:com.adobe.xmp`), o módulo `metadata/xmp_reader.py`
interpreta o XML como campos técnicos legíveis, incluindo atributos,
data original, nomes de namespaces, listas `rdf:Alt`/`rdf:Seq`,
origem digital IPTC e campos personalizados. A apresentação normal deixa
de transformar o XMP conhecido em uma longa sequência hexadecimal.

O pacote XML **original completo** é mantido em memória, separado da
lista de campos apresentados. Após o usuário clicar em **Verificar
metadados**, aparece o botão **Ver dados brutos**, tanto no Explorador
quanto no visualizador ampliado, quando houver conteúdo bruto. Essa janela
oferece seleção e cópia do XML, sem escrever no arquivo. Ao mudar a seleção
ou navegar para outro arquivo, os dados anteriores são descartados.

A interpretação usa XML local sem acesso à rede; DTD e declarações de
entidades são recusadas para evitar expansão insegura. Pacotes até 2 MiB
são suportados; estruturas malformadas ficam identificadas com aviso,
mantendo o XML original disponível quando estiver dentro do limite. A
quantidade e profundidade dos campos possuem limites técnicos explícitos.

Se o ExifTool estiver disponível, seus campos XMP interpretados continuam
sendo a fonte prioritária. O pacote XML bruto é recuperado pelo leitor
Pillow quando suportado, para que o botão de inspeção ainda possa ser
oferecido. Nem todos os formatos expõem seus dados brutos ao Pillow, e o
programa não deve alegar que a ausência do botão significa ausência de
metadados no arquivo.

Esta etapa **não implementa edição** de tags ou do XML original.

## Metadados completos — leitores locais sem filtro por privacidade

**Diretriz profissional:** a leitura é iniciada exclusivamente pelo botão
**Verificar metadados**; após o clique, o programa não oculta campos por
julgamento de sensibilidade ou finalidade. EXIF, GPS, autoria, comentários,
IPTC, XMP, ICC, dados de câmera e tags desconhecidas devem aparecer quando
algum leitor conseguir reconhecê-los. Grupos e nomes técnicos são mantidos,
para apoiar classificação, organização, SEO, GEO e futura edição. Ler não
significa alterar nem transferir os dados para outros serviços.

A implementação prioriza o **ExifTool**, quando já instalado localmente e
disponível no PATH do Windows. Ele é executado exclusivamente para o arquivo
escolhido, sem shell, sem download, sem recursividade e com timeout de 15 s.
Sua saída JSON agrupada cobre um conjunto muito maior de formatos: imagens,
vídeos, áudios, PDFs, documentos de escritório, compactados e outros,
dependendo do formato e do suporte da ferramenta. Não há dependência de
serviço online ou envio automático a IA.

Na ausência do ExifTool, o fallback usa **Pillow opcional** para imagens,
incluindo cabeçalhos, informações do decoder, todas as tags EXIF reconhecidas,
IFDs de câmera, GPS, interoperabilidade e outras estruturas acessíveis ao
Pillow. Se uma informação estiver em um padrão que Pillow não interpreta,
o programa registra a limitação do leitor; **não** conclui que o arquivo
não contém metadados. Arquivos não suportados continuam exibindo dados de
sistema de arquivos.

Limites de memória/tempo são **técnicos, não filtros de privacidade**:
saída JSON do ExifTool até 12 MiB; leitura com Pillow de imagens até 80 MiB;
até 2.000 campos no resultado apresentado e até 4.096 caracteres por valor;
campos binários em hexadecimal até 512 bytes, sempre identificando tamanho e
truncamento. Não se elimina uma tag por conter informações pessoais.

O botão **Editar metadados** permanece desabilitado. Uma implementação
posterior precisará de prévia, validação por formato, cópia de segurança
e confirmação explícita antes da gravação.

## Metadados sob demanda — somente leitura (primeira etapa)

No Explorador, **selecionar um arquivo** mostra apenas as propriedades
básicas já coletadas (nome, caminho, extensão, tamanho e modificação).
**Não inicia leitura de metadados internos.**

O usuário deve clicar em **Verificar metadados** para disparar uma tarefa
em segundo plano que examina **somente o arquivo selecionado**. A
verificação considera tamanho e data de modificação antes e depois,
descarta resultados de uma seleção anterior e exibe a fonte das
informações. O painel permite leitura de listas longas sem aumentar
desnecessariamente a largura do Explorador. Não há gravação de tags,
execução de macros nem envio ao Ollama.

O leitor universal, em `metadata/reader.py`, retorna informações do
sistema de arquivos para **qualquer arquivo regular**. ExifTool local é
preferido para metadados amplos de diferentes formatos; Pillow opcional
é o fallback de imagens, sem lista restritiva de tags. Quando não houver
leitor capaz de interpretar metadados internos, o programa informa a
limitação, sem afirmar que eles não existem.

Para habilitar EXIF, dentro do ambiente virtual V2:
`python -m pip install -e ".[gui,metadata]"`.
A instalação simples `.[gui]` continua suportada, sem extração EXIF.

**Editar metadados (futuro)** aparece desabilitado. Para liberar
edição, precisaremos de um fluxo próprio com seleção dos campos,
prévia do que mudará, backup ou recuperação segura quando viável,
confirmação explícita e testes por formato. Não editar metadados
nesta etapa.

## Navegação modular (primeira etapa)

A interface V2 utiliza seis abas permanentes:

1. **Início**: escolha da origem, análise inicial, consulta rápida opcional
   e atalho para Organizar.
2. **Biblioteca**: *Acervo* (busca e filtros), *Inventário* (prévia e
   catalogação) e *Visão geral* (origens e snapshots no SQLite).
3. **Documentos**: atalhos para consultar documentos, planilhas e
   apresentações por categoria ou extensão no Acervo. Esses atalhos não
   extraem texto nem abrem o conteúdo dos arquivos.
4. **Organizar**: *Movimentação*, *Simulação por data* e
   *Duplicatas (SHA-256)*. Reutiliza as operações e autorizações existentes.
5. **Agente IA**: consulta local ao Ollama e suas ferramentas de leitura
   e simulação, sem executar movimentações.
6. **Configurações**: seleção do modelo Ollama e preferências de data.

O antigo botão *Avançado* foi substituído pela navegação permanente.
A aba Documentos ainda não possui leitor de metadados interno,
renomeação nem análise de conteúdo: nesta etapa, são apenas acessos
a filtros do catálogo existente.

Os resultados da organização são exibidos também em Organizar, sem
criar uma segunda fila ou duplicar o motor de movimentação. A tela
de Início não contém mais os botões de autorização para mover.

## Painel Início compacto e origem única

Na interface maximizada, a **pasta ativa da sessão** no cabeçalho é a
única seleção de origem apresentada no Início. O campo duplicado
*Pasta de origem* e seu botão *Escolher pasta* foram retirados dessa área.
Os handlers existentes continuam reutilizando o mesmo controle de origem
do Inventário; nenhum segundo estado de pasta foi criado.

O Início concentra **Analisar pasta ativa e subpastas**, o acesso à
organização e o resumo da última análise. A caixa de aviso redundante
foi removida e o espaço flexível passou para o fim do layout, de modo
que o monitor maximizado não estique os blocos informativos.

A seleção de destino permanece exclusivamente no fluxo Organizar.
O futuro explorador de arquivos e suas miniaturas pertencerão à Biblioteca,
sem sobrecarregar o Início.

## Faixa global compacta e análise recolhível

A pasta ativa tem um campo de largura limitada na faixa superior do ArchivIA.
Na mesma linha permanecem **Escolher pasta**, **Limpar**,
**Analisar pasta e subpastas** e **Organizar arquivos**. Esses botões
reutilizam os handlers existentes e não criam outros estados de origem.
Quando a opção de organização é utilizada, abre a área Organizar da
navegação lateral, sem movimentar arquivos automaticamente.

Na área Início, **Consultas e catalogação** continua opcional e recolhida
por padrão. O relatório principal também fica recolhido inicialmente,
sob **Análise e resultados (ver detalhes)**; após a análise, seu título
passa a **Análise concluída (ver detalhes)**. Abrir ou recolher o painel
não descarta o relatório, que continua espelhado na aba Organizar.
As informações operacionais e de erro continuam disponíveis mediante
abertura explícita do painel.

O objetivo é reservar a região central para o futuro Explorador Visual
da Biblioteca, preservando as confirmações e o isolamento do catálogo.

## Relatório de análise sem rolagem aninhada

O painel recolhível **Análise e resultados** utiliza `ExpandingReport`,
um controle somente leitura com altura determinada pelo texto exibido.
Ao abrir, suas linhas são apresentadas integralmente e não há barra de
rolagem vertical própria do campo. Ao recolher, o relatório permanece
em memória para consultas posteriores.

Caso um relatório longo exceda a área disponível na janela, a rolagem
permanece na página **Início** (`QScrollArea`), evitando o corte de dados.
A aba **Organizar** continua com seu relatório independente; o ajuste
é apenas de apresentação, sem efeitos sobre inventário, movimentações
ou catálogo persistente.

## Janela maximizada e navegação à esquerda

A V2 inicia com `showMaximized()`, respeitando a área útil do monitor
e a barra de tarefas do Windows; não usa tela cheia exclusiva. As seis
áreas principais aparecem como comandos verticais à esquerda, com ícones
e seleção destacada. Um divisor redimensionável `QSplitter` separa
a coluna de navegação da área de trabalho.

O `QTabWidget` permanece internamente para preservar os atalhos já
homologados que selecionam áreas por índice ou widget, enquanto a barra
horizontal principal fica oculta. As subabas da Biblioteca e da
Organização permanecem visíveis no conteúdo. Nenhum comando da coluna
lateral inicia inventários ou movimentações.

Esta etapa não inclui ainda o explorador de miniaturas. Homologar a
navegação, a distribuição do espaço e o comportamento de restaurar e
maximizar antes de acrescentar os painéis visuais.

## Campos de data no Acervo

Os filtros **Modificado de** e **até** na Biblioteca → Acervo aceitam
digitação manual com máscara e também seleção pelo ícone de calendário.
O menu inclui **Limpar data** para desativar o filtro, sem usar datas
fictícias. Selecionar ou limpar uma data solicita nova consulta ao
catálogo; nenhuma movimentação ocorre.

As preferências existentes da aba Configurações continuam suportadas:
DD/MM/AAAA, AAAA-MM-DD e MM/DD/AAAA. Uma troca de formato preserva o
mesmo dia selecionado. O backend continua recebendo data ISO e consultando
a data de **última modificação**, não a de criação.

## Pasta ativa compartilhada na sessão

O campo **Pasta ativa da sessão**, abaixo do cabeçalho, define a origem
para Início, Inventário, Organizar, Documentos e Agente IA. A pasta
continua selecionada ao alternar abas. **Limpar** encerra o contexto
temporário. A seleção não é armazenada nas preferências do Windows,
não é enviada ao Ollama por si só e desaparece ao fechar o programa.

Em **Biblioteca → Acervo → Consultar**, escolha explicitamente:

- **Catálogo salvo (SQLite)**: consulta os snapshots anteriores com histórico
  e filtros, sem ficar automaticamente restrito à pasta ativa.
- **Pasta ativa (sessão)**: consulta apenas o snapshot temporário dessa pasta
  e suas subpastas. Clique em **Listar catálogo** para a primeira consulta,
  ou **Atualizar pasta ativa** para refazer o inventário e consultar novamente.

Os atalhos da aba Documentos abrem os filtros do Acervo, respeitando
a fonte escolhida. Uma consulta da pasta ativa não grava snapshots no
SQLite persistente. Para salvar um inventário, utilize explicitamente
a opção de catalogação da Biblioteca → Inventário.

Ao mudar ou limpar a pasta, a prévia, a seleção de movimentos e o catálogo
temporário antigos são invalidados. Após uma movimentação, a pasta continua
selecionada, mas a análise temporária é invalidada: uma próxima consulta
faz novo inventário. Alterações externas realizadas fora do ArchivIA
exigem **Atualizar pasta ativa**; a seleção de pasta não implica monitoramento
contínuo do disco.

## Categorias organizáveis

O inventário já reconhece os nove grupos abaixo. A V2 habilita a seleção
desses mesmos grupos tanto na organização supervisionada da tela Início
quanto nas simulações de organização por data e no agente local.

| Categoria interna | Interface | Exemplos |
| --- | --- | --- |
| imagem | Imagens | jpg, png, webp, avif |
| video | Vídeos | mp4, mkv, mov |
| audio | Áudios | mp3, wav, flac |
| documento | Documentos | pdf, docx, txt, md, epub |
| planilha | Planilhas | xlsx, csv, ods |
| apresentacao | Apresentações | pptx, odp |
| compactado | Compactados | zip, rar, 7z, tar |
| codigo | Código-fonte | py, php, js, json, sql |
| outro | Outros arquivos | extensões não mapeadas e arquivos sem extensão |

As categorias são determinadas **exclusivamente pela extensão**. O programa
não lê, abre, interpreta, executa ou extrai o conteúdo desses arquivos para
decidir a categoria. Arquivos de extensão desconhecida, inclusive executáveis,
podem aparecer em **Outros arquivos**; selecione e confirme conscientemente.

Cada planejamento organiza **uma categoria por vez**. A opção de reunir
simultaneamente todos os tipos em uma única operação não foi introduzida aqui:
exige projeto específico para os destinos e prevenção de colisões globais.

## Segurança preservada

- A prévia não move arquivos; movimentações dependem de aprovação explícita.
- Os destinos precisam existir. A operação não cria pastas arbitrariamente.
- Nunca há sobrescrita. Conflitos de nomes bloqueiam a execução automática.
- O SHA-256 valida a cópia antes da eventual remoção da origem.
- A verificação do arquivo e dos caminhos acontece novamente na execução.
- A seleção **Incluir subpastas** mantém o comportamento V1. Desmarcada,
  analisa e organiza somente arquivos diretamente na pasta escolhida.
- Arquivos dentro da pasta de destino, quando esta fica dentro da origem,
  não entram novamente no plano.
- Arquivos ZIP, scripts e executáveis são tratados como bytes de arquivos:
  o ArchivIA não abre ou executa seus conteúdos.

## Homologação no Windows

Dentro de `D:\\PROJETOS\\archivia_v2`, com ambiente virtual ativo:

```bash
git pull origin develop/v2.0.0
python -m unittest discover -s tests -v
archivia-gui
```

Realize primeiro a prévia em uma pasta descartável com amostras dos grupos.
Confirme a opção **Incluir subpastas** em ambos os estados.
Valide bloqueios de nomes duplicados e verifique se o resultado dos
movimentos preserva os bytes e os documentos existentes.

O selo `V2 · Desenvolvimento` aparece à direita do rodapé; a janela também
é identificada como ArchivIA V2.

## Conflitos entre nomes-base no planejamento e na fila

Ao reunir arquivos de diferentes subpastas em um único destino, dois
`README.md` ou nomes equivalentes com diferenças de maiúsculas/minúsculas
não podem ser escolhidos automaticamente. A V2 marca **todas as ocorrências
que disputam o mesmo nome-base como bloqueadas**, antes da execução.

Esses arquivos não são excluídos nem sobrescritos. Outros arquivos com
nomes livres continuam disponíveis para mover. Se um plano anterior ou
alterado apresentar uma proposta com nome ambíguo, o executor registra
o item como bloqueado e a fila prossegue; erros imprevistos ou falhas de
integridade continuam interrompendo a operação.

O relatório final distingue:
- bloqueios detectados no planejamento, que **não entram na fila**;
- bloqueios encontrados na execução, que contam como processados;
- erros que interrompem a fila;
- arquivos pendentes, que **não foram tentados** na execução.

Se uma movimentação anterior foi interrompida, gere nova prévia antes de
continuar: arquivos já movidos não devem ser enviados novamente.

## Limitações intencionais

- Ainda não há classificação por conteúdo, IA semântica ou extração de arquivos.
- Não há movimentação simultânea de todas as categorias em um único clique.
- Não há desfazer automático de lotes concluídos.
- `outro` é uma categoria genérica, não uma autorização para executar arquivos.
