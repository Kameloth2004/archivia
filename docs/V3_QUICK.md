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
