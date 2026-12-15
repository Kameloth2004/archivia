# V3 — Bloco B

Entrega visual: página inicial com indicadores da sessão, atalhos, seleção de tema com esquema de prévia, tokens compartilhados entre Qt Quick e Widgets, estilos específicos Graphite Pro, Cyber Neon e Glass Light, navegação compacta, grade/lista e painéis recolhíveis.

Visualizadores e editor continuam usando Qt Widgets e motores existentes. A modernização aplica paleta e estilos locais às janelas; não constitui reescrita em QML. Canvas e gráficos especializados preservam sua renderização original. As três identidades compartilham a arquitetura funcional. Glass usa superfícies claras e gradientes, não blur real. Cyber usa geometria e iluminação estáticas, sem animações pesadas. Não há telemetria, dados pessoais, fontes remotas ou novos modelos.

CI captura Explorador, Início e Configurações em cada tema; testes verificam contratos de navegação, tema e estilo de diálogos. Fidelidade aos conceitos originais e usabilidade real exigem inspeção visual posterior. Nenhuma alteração nos executores do Bloco A.

## Verificação de legibilidade

A execução inicial de CI exibiu quadrados no lugar dos caracteres no Windows offscreen. A captura configura a pasta de fontes do sistema, determinada em tempo de execução, e registra fontes já instaladas apenas no processo de captura. Um probe Qt Quick utiliza a fonte do título real e verifica seis glifos distintos, incluindo acentos. Capturas vazias ou quase uniformes também são rejeitadas em todas as páginas. Não são redistribuídos arquivos de fonte. A aplicação desktop mantém o comportamento normal; o probe não substitui inspeção visual ou testes de legibilidade em DPI real.
