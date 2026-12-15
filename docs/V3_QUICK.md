# V3 — protótipo visual independente

Executar `archivia-v3` após instalar `pip install -e ".[gui]"`. A entrada `archivia-gui` mantém a interface legada. Inicialmente, o protótipo usa dados sintéticos; a leitura local exige seleção explícita de pasta. Operações de organização e análise continuam desabilitadas.

Aparência: Graphite Pro, Cyber Neon e Glass Light compartilham a estrutura inicial. Configurações → Aparência e seletor superior alteram a mesma propriedade. A preferência é gravada em QSettings, namespace ArchivIA / ArchivIA V3, separado da V2; valores desconhecidos retornam a Graphite Pro. Capturas e testes não usam configurações pessoais.

CI: suíte Windows/Linux, teste QML em processo separado, capturas PNG por tema em artefatos quick-previews. Captura manual: `python scripts/capture_quick_v3.py --output quick-previews`. As capturas offscreen usam renderização por software e não comprovam fidelidade visual, desempenho GPU ou integração funcional.

Componentes compartilhados: Theme.qml, CommandButton.qml, SectionPanel.qml. Graft habilitado na branch V3; o mapa estrutural não substitui inspeção da camada QML. Não duplicar serviços existentes nem contornar autorização explícita.

## Segundo incremento visual

Árvore virtual de categorias, grade de 24 itens sintéticos, ícones SVG próprios, ilustrações vetoriais de mídia, painel Inspector compartilhado e filtros/seleção. As ilustrações são placeholders, não miniaturas de arquivos reais. A pasta visual é virtual. Os controles de análise/organização continuam desativados. Testes verificam filtros, descarte de seleção obsoleta e persistência de tema. SVGs incluídos no pacote Python. A estrutura ainda é compartilhada entre as três paletas; acabamento específico e integração real permanecem pendentes.

## Terceiro incremento

IconGlyph usa Item com Image interno: evita escrever implicitHeight/implicitWidth somente leitura. A nova ponte QuickCatalog reutiliza inventory(..., recursive=False) em uma thread; lista apenas arquivos da pasta escolhida, sem conteúdo, recursão, SQLite ou mutações. Publica 120 registros por página; o filtro e a ordenação abrangem as páginas carregadas, não o acervo inteiro. A varredura inicial mantém metadados da pasta em RAM; acervos enormes exigirão avaliação posterior. É possível retornar ao modo sintético. As categorias não são diretórios reais; miniaturas reais, navegação física, metadados internos e demais serviços ainda não foram conectados. Teste QML inclui fixture de leitura local e retorno à demonstração. Captura rejeita imagens uniformes ou quase vazias.

## Quarto incremento

Subpastas reais, subida limitada à origem escolhida, atualização manual e miniaturas de imagens via QuickThumbnails/Qt Quick. O helper safe_directory foi extraído do Explorador legado para compartilhamento, sem alterar sua lógica. O provedor utiliza decode_preview, limita bytes/pixels, revalida identidade antes e depois e descarta identificadores de pastas anteriores. Sem gravação em arquivos pessoais. A lista mantém metadados em RAM; filtros e subpastas visíveis continuam limitados às páginas carregadas. Vídeos e áudios ainda usam ícones; a captura usa somente dados sintéticos. Testes de navegação e leitura atualizados.

## Quinto incremento — mídia e metadados

Áudio: utiliza generate_audio_thumbnail da V2 (capa incorporada ou fallback musical), sob o limite inicial de 40 MiB. Vídeo: botão explícito de prévia para o item selecionado, reutiliza VideoThumbnailService e publica quadro em memória após revalidação; não gera automaticamente todos os vídeos. O serviço mantém timeout/cache próprios. Falhas preservam o ícone. Metadados: botão explícito, MetadataTask na fila de trabalho existente, leitura e relatório da V2 (ExifTool opcional/Pillow), saída em texto simples; invalidação ao trocar seleção/pasta. Dados brutos EXIF/XMP e visualizadores completos ainda pendentes. Testes verificam imagem real, identidade, descarte de geração, resultado de metadados e integração do provedor com áudio simulado e quadro de vídeo sintético; não comprovam codecs físicos ou inferência GPU. Nenhuma gravação na origem. A busca e ordenação continuam limitadas à página carregada.

## Sexto incremento — visualizadores e restauração

A entrada archivia-v3 usa QApplication (compatível com Qt Quick e Widgets). Duplo clique em arquivo e botão Visualizar abrem FilePreviewDialog existente, incluindo zoom, navegação pela lista filtrada carregada, player e dados brutos conforme suporte da V2. O botão Restaurar abre RestorationDialog para extensões aceitas; filtros, histórico, projetos e provedores IA continuam no editor existente. São janelas Widgets transitórias, não reescritas QML. A ponte valida origem e identidade antes de abrir, impede abertura simultânea, não executa arquivos e não inicia exportação ou inferência automaticamente. Exportação e projetos continuam explícitos e seguem regras do editor legado; atualizar a pasta depois de salvar. Testes verificam despacho, ordem, rejeição de caminhos/identidade e chamadas de diálogos simulados; não substituem homologação interativa, codecs e modelos reais. O núcleo de organização ainda não está conectado.

## Sétimo incremento — catálogo e agente de consulta

Inventário não recursivo da pasta atual, prévia de 50 registros, gravação explícita e revalidação via catalog_verified_preview (padrão recursivo legado preservado). Banco independente em GenericDataLocation/ArchivIA/V3/catalogo.sqlite3; nenhuma migração automática. Histórico de 100 snapshots recentes, seleção, filtros de nome/categoria/extensão e paginação SQL de 50 registros. Biblioteca e Documentos compartilham página, categoria selecionada manualmente. Agente Ollama usa modelo digitado e snapshot fixo; somente resumo e busca permitidos no despacho. Sem executores ou planejamento. Teste com SQLite real e Ollama simulado. Recursão, filtros de datas, origens agregadas, descoberta de modelos e organização pendentes.
