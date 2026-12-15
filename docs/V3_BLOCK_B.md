# V3 — Bloco B

Entrega visual: página inicial com indicadores da sessão, atalhos, seleção de tema com esquema de prévia, tokens compartilhados entre Qt Quick e Widgets, estilos específicos Graphite Pro, Cyber Neon e Glass Light, navegação compacta, grade/lista e painéis recolhíveis.

Visualizadores e editor continuam usando Qt Widgets e motores existentes. A modernização aplica paleta e estilos locais às janelas; não constitui reescrita em QML. Canvas e gráficos especializados preservam sua renderização original. As três identidades compartilham a arquitetura funcional. Glass usa superfícies claras e gradientes, não blur real. Cyber usa geometria e iluminação estáticas, sem animações pesadas. Não há telemetria, dados pessoais, fontes remotas ou novos modelos.

CI captura Explorador, Início e Configurações em cada tema; testes verificam contratos de navegação, tema e estilo de diálogos. Fidelidade aos conceitos originais e usabilidade real exigem inspeção visual posterior. Nenhuma alteração nos executores do Bloco A.
