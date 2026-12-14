# V3 — protótipo visual independente

Executar `archivia-v3` após instalar `pip install -e ".[gui]"`. A entrada `archivia-gui` mantém a interface legada. Nenhum dado pessoal ou serviço real é acessado pelo protótipo; os cartões são sintéticos e comandos reais desabilitados.

Aparência: Graphite Pro, Cyber Neon e Glass Light compartilham a estrutura inicial. Configurações → Aparência e seletor superior alteram a mesma propriedade. A preferência é gravada em QSettings, namespace ArchivIA / ArchivIA V3, separado da V2; valores desconhecidos retornam a Graphite Pro. Capturas e testes não usam configurações pessoais.

CI: suíte Windows/Linux, teste QML em processo separado, capturas PNG por tema em artefatos quick-previews. Captura manual: `python scripts/capture_quick_v3.py --output quick-previews`. As capturas offscreen usam renderização por software e não comprovam fidelidade visual, desempenho GPU ou integração funcional.

Componentes compartilhados: Theme.qml, CommandButton.qml, SectionPanel.qml. Graft habilitado na branch V3; o mapa estrutural não substitui inspeção da camada QML. Não duplicar serviços existentes nem contornar autorização explícita.

## Segundo incremento visual

Árvore virtual de categorias, grade de 24 itens sintéticos, ícones SVG próprios, ilustrações vetoriais de mídia, painel Inspector compartilhado e filtros/seleção. As ilustrações são placeholders, não miniaturas de arquivos reais. A pasta visual é virtual. Os controles de análise/organização continuam desativados. Testes verificam filtros, descarte de seleção obsoleta e persistência de tema. SVGs incluídos no pacote Python. A estrutura ainda é compartilhada entre as três paletas; acabamento específico e integração real permanecem pendentes.
