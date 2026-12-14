# V3 — protótipo visual independente

Primeiro incremento Qt Quick/QML. Executar `archivia-v3` após instalar `pip install -e ".[gui]"`. A entrada `archivia-gui` mantém a interface V2 funcional. Nenhum dado pessoal ou serviço real é acessado pelo protótipo. Os nomes e tipos da grade são sintéticos; os cartões ainda não exibem miniaturas reais. Navegação, busca de demonstração, seleção e três paletas são interativas; comandos reais permanecem desabilitados. O seletor é temporário, sem persistência. Graphite Pro é a referência prioritária; Cyber e Glass são somente variações de paleta, não layouts finalizados. A aprovação visual e integração de serviços são etapas posteriores.

Componentes compartilhados: Theme.qml, CommandButton.qml e SectionPanel.qml. Teste separado de processo evita conflito entre QApplication e QGuiApplication da suíte legada. Não duplicar serviços existentes nem contornar autorização explícita.
