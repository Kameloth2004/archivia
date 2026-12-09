# ArchivIA — Restauração fotográfica local

## Estado corrente — restauração regional e motor nativo (09/12/2026)

O editor V2 oferece diagnóstico regional, revisão do perfil periódico, correção residual com refinamento e perfil completo/complementar, luminosidade e cor, seleção/proteção, limite de deslocamento e prévia explícita. O caminho CPU usa Python/NumPy com extensão C++17 opcional (Wave, Pairwise, Coefficient Nodes, Wave Batch); a seleção automática mantém fallback. Ver [NATIVE_ENGINE.md](NATIVE_ENGINE.md) para contratos, benchmarks, testes e limites. Na fotografia de homologação, período 23,45 px e coerência 0,98; perfil completo reduziu RMS, mas faixas ainda visíveis no cabelo. Wave Batch não altera a qualidade matemática; próximo diagnóstico comparará hipóteses aditiva, multiplicativa e híbrida sem alterar pixels. Não confundir evidência periódica com prova de dano. As seções abaixo registram o desenvolvimento histórico.


## Decisão de produto (29/11/2026)

Por solicitação explícita do usuário, acrescentar um módulo opcional e reutilizável de preservação fotográfica. Esta é uma extensão delimitada de SCOPE.md, não uma autorização para transformar o ArchivIA em editor genérico. O inventário, catálogo, organização e agente continuam independentes.

## Contrato

- Processamento local, sem rede, telemetria ou downloads durante execução.
- Preservar geometria, expressão, idade aparente e textura original; não embelezar nem inventar marcas faciais. Pixels destruídos não podem ser recuperados com garantia de fidelidade.
- Núcleo recebe arrays e devolve novos arrays, sem acesso ao sistema de arquivos, SQLite, Qt, Ollama ou GPU. Não alterar o array original.
- Futuro adaptador de exportação: prévia, aprovação explícita, destino novo, recusa de sobrescrita, registro de parâmetros e vínculo ao original. Nenhum executor nesta fase.
- Dependências opcionais; instalação básica continua sem NumPy/PyTorch obrigatórios. PySide6 é a interface futura, sem Gradio adicional.
- Testes sintéticos em tests/, sem publicar retratos pessoais ou pesos.

## Sequência

1. Núcleo CPU: análise de frequência vertical e redução seletiva de bandas horizontais com NumPy FFT. Período explicitamente escolhido; sem detecção automática decisória.
2. Validar em imagens sintéticas e cópias locais privadas; comparar regiões dos olhos e boca, dimensões e diferenças. Não prometer remoção perfeita.
3. Máscaras de poeira e riscos; OpenCV inpainting localizado, com prévia da máscara e proteção de regiões sensíveis.
4. Correção de cores e ruído opcional.
5. Integração PySide6 em janela dedicada; comparação sincronizada, desfazer e exportação segura.
6. LaMa opcional, limitado à máscara; avaliar Microsoft Bringing Old Photos Back to Life separadamente (dependências antigas; sem aprimoramento facial).
7. Kandinsky ImageSR opcional: reaproveitar pesos externos, criatividade baixa, comparação e liberação de VRAM.
8. Histórico de derivados, lote e eventual ferramenta Ollama somente após contratos de segurança e validação.
9. Homologação offline e perfis de distribuição.

## Primeira implementação

Filtro experimental em memória, CPU, sem I/O. Estima componente comum às linhas usando mediana horizontal por canal, seleciona frequências próximas ao período informado e subtrai apenas a componente selecionada. Intensidade 0 preserva exatamente os pixels. Não é um filtro de riscos nem um restaurador generativo. Pode afetar detalhes horizontais reais, não serve para todos os padrões e exige comparação visual. Sem interface ou exportação nesta fase.

Os perfis oficiais existentes (Standard e dois Lite) permanecem; a distribuição definitiva dos motores neurais será definida após medição e homologação.

## Aceite

Testes sintéticos: redução de bandas conhecidas, preservação de dimensões/tipo, entrada intacta, intensidade zero, validação de parâmetros e imagem constante. Executar suíte anterior e testes novos no Windows. Nenhuma fotografia pessoal no Git. Não alegar homologação até obter resultados reais.

## Diagnóstico de bandas — segunda etapa

`analyze_horizontal_bands(image, min_period=3, max_period=32, limit=5)` retorna candidatos ordenados por amplitude estimada, com período em pixels e razão espectral. Usa diferenças do perfil mediano por linha, janela Hann e FFT; refina picos por interpolação. Não aplica o filtro automaticamente. A razão espectral não é probabilidade nem prova de dano: texturas horizontais reais podem produzir picos, e linhas irregulares ou inclinadas podem não ser identificadas. Os limiares iniciais (razão 8 e amplitude 1 nível de intensidade) são experimentais. Três testes novos cobrem período fracionário sintético, ausência de bandas em constante/gradiente e parâmetros inválidos. Homologação Windows e fotografia real pendentes.

## Detecção e reparo de partículas — etapa seguinte

`detect_dust()` identifica candidatos claros/escuros por contraste com a mediana local 5×5 e componentes conexos compactos, com limiar e área máxima configuráveis. Não altera a imagem. `repair_masked_pixels()` usa OpenCV Telea ou Navier-Stokes, copia somente pixels da máscara efetiva e respeita máscara booleana de proteção opcional. Máscaras acima de 10% da área são recusadas nesta fase. Esses limites são conservadores e experimentais; detalhes legítimos podem ser confundidos com poeira. Revisar a máscara antes de reparar. Não há detecção facial automática, interface, exportação ou alterações no inventário. OpenCV headless é dependência opcional do perfil restoration, para evitar introduzir outra interface gráfica. Quatro testes sintéticos novos; homologação Windows e calibração real pendentes.

## Homologação v2 e detecção de riscos

Em 29/11/2026, o usuário confirmou aprovação dos testes do módulo inicial e da suíte completa na v2; contagem total não informada. A branch de desenvolvimento é `feat/v2-media-autoplay-setting-2026-11-28` e o diretório local é `D:/PROJETOS/archivia_v2`.

`detect_scratches()` sugere máscaras de riscos claros e escuros por top-hat/black-hat morfológico e componentes conexos com retângulo orientado. Parâmetros iniciais: threshold=35, min_length=12, max_width=3, polarity=both; a razão comprimento/largura mínima é 4. Segmentos desconectados são avaliados separadamente, sem preencher lacunas. Componentes que tocam a borda são excluídos conservadoramente. Máscara de proteção opcional; reparo separado via `repair_masked_pixels()`. Não distingue semanticamente cabelo, olhos ou texturas de riscos. Cinco novos testes sintéticos aguardam execução no Windows. Nenhuma nova dependência, interface ou alteração de arquivos de mídia.

## Correção seletiva de manchas cromáticas

Usuário confirmou aprovação dos testes anteriores de riscos e da suíte solicitada. Novo filtro `correct_masked_stain()` opera somente em RGB, com máscara explícita da mancha e referência limpa não sobreposta, escolhida em material e iluminação comparáveis. Estima diferença robusta de cromaticidade em CIELAB, limita magnitude (40 unidades Lab por padrão), aplica intensidade configurável (0,5 por padrão) e transição interna de 3 pixels; preserva luminosidade Lab antes de reconversão RGB, sujeita a arredondamento e gamut. Não sintetiza textura. Máscaras protegidas e pixels externos ficam intactos, e o limite de 10% permanece. Não detecta manchas automaticamente nem corrige perda de informação, danos estruturais ou manchas puramente de luminosidade. Quatro testes sintéticos novos aguardam homologação. Sem novas dependências, I/O ou UI. Branch exclusiva v2.

## Ajustes gerais de cores

Usuário confirmou aprovação dos testes da etapa de manchas. `adjust_color()` oferece temperatura relativa (-1 a 1, azul/amarelo), matiz verde/magenta (-1 a 1), saturação (0 a 2, neutro 1) e rotação de matiz (-180 a 180 graus no plano cromático Lab). Os deslocamentos máximos de temperatura e matiz são 25 unidades Lab; não representam Kelvin. Luminosidade Lab é mantida antes da reconversão RGB, sujeita a arredondamento e gamut. `white_balance_reference()` utiliza uma região neutra explicitamente escolhida, ao menos 16 pixels não saturados, ganhos RGB linear limitados a 0,5–2,0 e intensidade 0–1 (padrão 0,5). Não presume que pele ou outras regiões sejam neutras. Ambas as funções aceitam máscara opcional de aplicação e proteção, preservam pixels externos e não alteram entrada. Ajustes globais de cor não estão sujeitos ao limite de 10% de reparos locais. Seis novos testes sintéticos aguardam homologação no Windows. Sem novas dependências ou UI, sem I/O. Branch exclusiva v2.

## Ajustes tonais

Usuário confirmou aprovação dos testes da etapa de cores. `adjust_tone()` aceita imagens uint8 RGB ou em escala de cinza, máscaras opcionais de aplicação e proteção, e retorna uma cópia. Exposição (-3 a +3 EV) aplicada em RGB linear, seguida de brilho (-1 a 1), contraste (0,5 a 2, neutro 1), gama (0,25 a 4, neutro 1), sombras e realces (-1 a 1) sobre luminosidade perceptual Lab. Gama acima de 1 clareia. Valores positivos de sombras/realces clareiam a respectiva faixa; pesos suaves e separados, preservando extremos preto/branco nessa etapa. Valores neutros preservam todos os pixels exatamente; fora da seleção efetiva os pixels permanecem idênticos. Ajustes fortes podem recortar detalhes e cores, e não recuperam informação perdida. Seis novos testes sintéticos aguardam homologação Windows. Sem novas dependências, I/O ou UI; branch exclusiva v2.

## Redução de ruído

Usuário confirmou aprovação dos testes da etapa tonal. `reduce_noise()` utiliza Non-Local Means do OpenCV por canal, em cinza ou Lab, e mistura o resultado com o original. Intensidade 0–1 (padrão 0,35), luminância 0–20 (padrão 6), cromaticidade 0–20 (padrão 8), preservação de detalhes 0–1 (padrão 0,75). Gradientes Sobel sobre luminância suavizada reduzem a mistura junto a bordas; não há reconhecimento facial nem garantia de preservar grão/textura fina. Janela de comparação 7 e busca 21; processamento CPU pode ser lento em imagens grandes. Máscaras opcionais de aplicação e proteção garantem igualdade dos pixels externos à seleção efetiva. Intensidade zero ou todos os canais desativados retornam cópia exata. Conversão Lab de 8 bits pode causar pequenas diferenças cromáticas mesmo ao filtrar apenas um componente. Cinco testes sintéticos novos aguardam homologação Windows. Sem novas dependências, I/O ou UI; branch exclusiva v2. Próxima etapa: janela de restauração PySide6 independente, com prévia e exportação segura após especificação.

## Primeira janela gráfica de restauração

Usuário confirmou aprovação dos testes de redução de ruído, concluindo a homologação automatizada dos 36 testes do motor convencional. `gui_restoration.py` contém janela PySide6 independente, aberta pelo menu de contexto Restaurar fotografia do Explorador. Reutiliza `verified_file` e `ZoomImageView` do visualizador; leitura verificada antes/depois, Qt com orientação automática, teto de 80 MiB e 8 megapixels, somente imagem estática sem alfa. Decodificação e filtros em QThread; fechamento bloqueado durante processamento. Comparação original/prévia lado a lado, zoom individual e botões de ajuste simultâneo. Quatro grupos iniciais: FFT manual, cores, tonalidade e ruído. Cada prévia parte do original, não acumula filtros. Nenhum salvamento/exportação, máscaras editáveis, histórico, zoom sincronizado por roda/arraste ou integração neural nesta entrega. Formatos sem suporte Qt não têm fallback nesta janela inicial. Dois testes de conversão RGB e contrato de parâmetros aguardam homologação; teste visual Windows necessário. Sem alteração do núcleo ou dependências. Branch exclusiva v2.

## Correção de compatibilidade RGBA

Na homologação visual, Adriano_01.png foi rejeitado devido ao canal alfa. O adaptador Qt agora aceita RGB e RGBA, preserva a ordem e os valores do alfa decodificado e mantém RGB de pixels totalmente transparentes na saída; passa somente RGB ao motor. Pixels transparentes ainda podem influenciar estimativas de vizinhança dos filtros, portanto não há garantia de ausência de halos em imagens com transparência real. Nenhuma exportação, conversão de arquivo original ou mudança do núcleo. Três testes novos de regressão (RGBA, leitura PNG sintético, aplicação com alfa) aguardam execução Windows. Os limites de resolução, formato estático e tamanho permanecem. Branch exclusiva v2.

## Diagnóstico FFT na interface

Homologação visual confirmou abertura de PNG RGBA e efeito dos filtros de cores e tonalidade; efeito FFT observado após ajustar período. Nova régua de dois cliques no painel Original usa coordenadas da cena (pixels da imagem), divide distância vertical absoluta pelo número de intervalos (linhas contadas menos um). Coordenadas do cursor nos dois painéis. Detecção automática em worker usa analyze_horizontal_bands, até dez candidatos entre 3 e 128 px respeitando altura. Seleção explícita, controles de harmônicas inteiras 1–8 e largura 0,5–2 bins. Gráfico de barras dos picos candidatos (não espectro contínuo completo). Zoom e deslocamento sincronizados por transformação e centro, com atualização agrupada e proteção contra recursão; diferenças de tamanho de viewport podem limitar alinhamento nas bordas. Substituição de prévia sem reset do zoom. Métricas RGB: percentual de pixels visíveis com qualquer canal alterado, diferença absoluta média por canal e máxima (0–255), excluindo alfa zero. Não são medidas de qualidade da restauração. Cinco testes puros novos aguardam homologação; sincronização, régua e gráfico exigem teste visual Windows. Filtros de poeira/riscos e máscaras editáveis permanecem pendentes na interface. Sem dependências adicionais ou exportação. Branch exclusiva v2.

## Filtros complementares de linhas horizontais

`reduce_residual_bands()` subtrai resíduos do perfil mediano por linha em relação à mediana vertical local, com raio inteiro 2–32 (padrão 4, limitado pela altura), limiar 4, intensidade 0,75 e deslocamento máximo 30 níveis. Não exige periodicidade. Hipótese: faixas estreitas aditivas aproximadamente horizontais e comuns à largura; detalhes horizontais legítimos podem ser afetados. `interpolate_horizontal_damage()` recebe máscara booleana explícita e interpola segmentos verticais entre vizinhos não marcados; ignora segmentos nas bordas superior/inferior, acima da largura máxima (padrão 4 pixels) ou com pixels protegidos dentro do segmento. Limite de 10% de área selecionada; não detecta linhas automaticamente. Ambos aceitam RGB/cinza, preservam entrada e não usam IA, I/O ou dependências novas. Sete testes sintéticos novos aguardam homologação. Primeira entrega de motor independente; interface e encadeamento cumulativo com aplicar/desfazer serão etapa seguinte. Não garante eliminação total nem recuperação de detalhe destruído. Branch exclusiva v2.

## Aplicação cumulativa e filtro adaptativo na interface

Usuário confirmou que arquivos ausentes no Explorador estavam relacionados à paginação e pediu prosseguir somente com filtros; Explorador não alterado. `restoration_session.py` mantém original imutável, estado aplicado e prévia pendente, histórico recente limitado a oito operações desfazíveis (estados antigos descartados), desfazer/refazer, descarte e reset explícito. Nova prévia parte do estado aplicado, não da prévia anterior. Alterar parâmetros/filtro invalida prévia pendente. Métricas da prévia comparam com original; após navegar histórico, são recalculadas na próxima prévia. Diagnóstico automático FFT usa estado aplicado; painel esquerdo continua original. Filtro adaptativo integrado com raio inteiro, limiar, intensidade e correção máxima. Interpolação seletiva ainda aguarda ferramenta de máscara, bem como poeira/riscos. Cinco testes novos de sessão aguardam execução Windows. Sem exportação, novas dependências ou alterações na main. Histórico somente em memória, descartado ao fechar; limite escolhido para conter RAM. Homologação visual e eficácia em fotografias reais pendentes.

## Máscaras na interface de restauração

Usuário confirmou aprovação de todos os testes da etapa cumulativa. Três filtros adicionais na janela: Interpolação de linhas, Poeira e partículas, Riscos e arranhões. A máscara é editada no painel direito sobre o estado aplicado; sobreposição vermelha sem modificar a imagem, pincel quadrado por clique, borracha, marcação/apagamento de linhas inteiras e modo Navegar. Detecção de poeira/riscos em worker com limiar configurável; demais parâmetros do detector mantêm padrões do motor. Seleção explícita revisável antes de gerar prévia; máscara acima de 10% rejeitada, alfa zero excluído do reparo. Interpolação usa largura máxima e intensidade; poeira/riscos usam Telea e raio configurável. Histórico registra quantidade de pixels marcados, não a geometria da máscara. Máscara descartada ao aplicar, desfazer/refazer, descartar prévia ou mudar filtro. Não há pintura contínua por arraste, máscara persistente de proteção ou exportação nesta entrega. Quatro testes sintéticos novos aguardam homologação Windows; teste visual e qualidade real pendentes. Nenhuma nova dependência, alteração do Explorador ou main.

## Tela cheia e pincel circular

Após avaliação visual do usuário, janela de restauração ganhou maximização nativa e alternância tela cheia pelo botão ou F11, sem recriar sessão. Pincel de marcar/apagar passou de quadrado a disco rasterizado, diâmetro em pixels da imagem (1–99), com geometria compartilhada entre máscara e contorno desenhado na cena; acompanha zoom e alteração do tamanho. Contorno duplo preto/branco, cursor nativo oculto sobre a imagem. Modo linha inteira mostra faixa horizontal correspondente à espessura; modo régua mantém cruz. Dois testes geométricos novos aguardam homologação Windows. Edição continua por cliques; pintura contínua ainda pendente. Nenhuma alteração do Explorador, motor de filtros, dependências ou main.

## Exportação de imagem restaurada

Usuário confirmou funcionamento visual da tela cheia e pincel circular e autorizou exportação com PNG padrão e outros formatos. Botão Salvar como exporta a prévia pendente, se houver, ou estado aplicado, em resolução decodificada integral, sem sobreposição de máscara. PNG padrão, JPEG com qualidade 1–100 (95 padrão), TIFF deflate, BMP e WebP lossless se codec disponível. JPEG/BMP aceitam RGBA somente com alfa integralmente opaco; outros preservam alfa. Não copia EXIF/ICC ou outros metadados nesta etapa. Pillow declarado no extra restoration. Codificação em arquivo temporário na pasta destino e publicação exclusiva por hard link, sem sobrescrita inclusive em corrida; sistemas sem hard links (ex. FAT/exFAT) podem recusar exportação, sem fallback inseguro. Aviso ao fechar compara digest do resultado visível com original e última exportação; histórico permanece em memória e não é projeto persistente. Cinco testes novos aguardam execução Windows, além da homologação visual. Branch exclusiva v2; Explorador e main inalterados.

## Referências cromáticas na interface

Usuário confirmou salvamento funcional. Filtros Manchas cromáticas e Equilíbrio de branco integrados ao painel de restauração, sem alterar motor. Mancha selecionada em vermelho e referência em ciano, no painel direito, por pincel circular; seleção não sobreposta. Balanço de branco usa referência neutra e tratamento global. Exclui alfa zero das amostras, exige ao menos 16 pixels visíveis em cada região relevante; motor ainda exige 16 pixels não saturados para balanço. Mancha limitada a 10% da área. Prévia cumulativa, histórico e exportação reutilizados. Três novos testes de máscaras aguardam execução Windows. Pintura contínua, proteção persistente, exportação de metadados, projetos e IA local permanecem pendentes. Sem novas dependências ou mudanças na main.

## Pintura contínua e proteção durante a sessão

Usuário confirmou aprovação dos testes dos filtros cromáticos. Pincel e borracha permitem traçados contínuos por segmentos interpolados em coordenadas de imagem; atualização de sobreposição agrupada a cada 40 ms. Máscara verde independente, editável por pincel próprio, permanece ao trocar filtros e navegar no histórico; limpar explicitamente ou fechar sessão a descarta. Exibir proteção afeta somente visualização. Todos os filtros preservam exatamente os pixels protegidos do estado imediatamente anterior ao filtro; reparos locais excluem pixels protegidos da seleção efetiva. Não restaura retroativamente pixels já tratados, não impede influência de vizinhança nos demais pixels e não se aplica a navegação do histórico. Histórico registra contagem protegida, sem persistir geometria. Quatro testes novos aguardam homologação Windows e desempenho visual. Sem novas dependências ou alterações na main. Desfazer traçados de máscara, projetos persistentes e modelos neurais permanecem pendentes.

## Histórico independente de máscaras

Usuário confirmou aprovação dos 76 testes anteriores e autorizou esta etapa. `restoration_mask_history.py` mantém três históricos separados (tratamento, referência e proteção), com até 12 operações por categoria e snapshots compactados a um bit por pixel. Cada gesto pressionar/arrastar/soltar é uma operação; detecção automática e limpeza explícita também são reversíveis. Ctrl+Z/Ctrl+Y e botões específicos atuam na categoria escolhida, automaticamente selecionada ao pintar. Alteração de máscara invalida somente prévia pendente, sem desfazer filtros aplicados. Sobreposição entre tratamento e referência não é permitida, inclusive na recuperação de snapshots; em conflito a operação é recusada. Máscaras de tratamento/referência e respectivos históricos são reiniciados ao mudar filtro ou estado aplicado, conforme ciclo existente; proteção e seu histórico persistem na sessão. Sem persistência em disco. Seis testes novos aguardam execução Windows e homologação dos gestos e atalhos. Nenhuma dependência nova ou mudança na main.

## Projetos de restauração

Usuário confirmou os 82 testes anteriores. Formato .archivia versão 1 usa ZIP, manifesto JSON e blocos binários endereçados por SHA-256, preservando original decodificado, estados de filtros, prévia, máscaras, históricos e parâmetros. Limites de 8 MP e 420 MB descompactados; publicação por hard link sem sobrescrita. Abertura dentro da janela de restauração. Seis testes adicionados; aprovação ainda não confirmada. Captura posterior confirmou presença dos botões e dez filtros na interface.

## Histogramas, níveis, curvas e nitidez

Três filtros novos em restoration_detail.py e gráficos Qt em gui_restoration_charts.py. Histogramas comparativos original/resultado com 256 bins, canais R/G/B e luma BT.601, excluindo alfa zero. Níveis com canal composto ou individual, pontos de entrada/saída e gama; curvas com cinco nós fixos e interpolação linear monotônica, gráfico de prévia dos parâmetros (sem arrastar nós). Nitidez por máscara de realce de luma, raio fracionário, intensidade e limiar; seleção vermelha opcional, sem seleção aplica globalmente. Proteção verde preservada pelo fluxo existente. Parâmetros escalares compatíveis com projetos v1. Sete testes sintéticos novos aguardam homologação; interface e gráficos também. Sem dependências novas, alterações na main ou integração neural.

## Contraste local, desfoque e iluminação desigual

Usuário confirmou aprovação dos 95 testes após correção da API pública (9b140f6). Três filtros adicionais: CLAHE sobre L* Lab com mistura de intensidade, limite de contraste e divisões por eixo; desfoque gaussiano RGB com raio fracionário e mistura; compensação aproximada de iluminação por campo de luma gaussiano em resolução reduzida, centrado na mediana, com deslocamento limitado. Todos aceitam máscara opcional e proteção, são expostos por restoration.py e a interface usa essa API única. Sem máscara, tratamento global; a proteção preserva bytes do estado anterior. Iluminação não distingue estruturas reais de variação luminosa, CLAHE pode acentuar ruído, e desfoque pode perder detalhes. Cinco testes novos aguardam execução Windows, assim como a avaliação visual. Sem novas dependências, alterações na main ou no Explorador.

## Pincel de clonagem

Usuário confirmou aprovação dos 100 testes anteriores. Ferramenta manual separada dos filtros paramétricos, selecionável na mesma lista. Ativar Pintar com carimbo, Alt+clique no painel direito para escolher origem, clicar/arrastar para copiar pixels com deslocamento constante por gesto. Motor restoration_clone.py usa snapshot do estado aplicado no início de cada traçado, pincel circular de 1–99 px, opacidade e dureza de 0 a 1. Sobreposições dentro do mesmo gesto usam peso máximo, sem acumular opacidade; cada gesto concluído registra um tratamento no histórico existente (até oito operações). Origem reinicia em cada novo gesto a partir do ponto escolhido; não há modo alinhado entre gestos. Pixels protegidos e alfa preservados; amostras totalmente transparentes e regiões fora da imagem ignoradas. Prévia atualizada durante o gesto e tratamento aplicado ao soltar. Projetos guardam resultado, histórico e parâmetros do pincel, não a origem ativa. Sete testes sintéticos novos aguardam execução Windows; fluidez e interação Alt+clique ainda precisam de avaliação visual. Nenhuma dependência nova ou alteração na main.

## Granulação, correção de desfoque e monocromático

Usuário confirmou aprovação dos 107 testes anteriores. Três filtros adicionais integrados via API pública restoration.py, com seleção opcional e proteção. Granulação: filtro bilateral de luma, raio inteiro e sensibilidade tonal, mistura limitada. Correção de desfoque: deconvolução iterativa Landweber com PSF gaussiana presumida, parada precoce e limite de deslocamento; não recupera informação ausente, pode acentuar ruído ou halos e não modela movimento. Monocromático: pesos RGB não negativos normalizados, intensidade de mistura, saída RGB com canais iguais quando intensidade 1 nas áreas selecionadas. Cinco testes novos aguardam homologação Windows. Total previsto: 112 testes de restauração, 19 filtros e uma ferramenta de clonagem. Sem novas dependências, alterações na main ou integração neural. Próximas etapas: organização da interface e auditoria dos recursos antes da IA local.

## Interface de restauração em três painéis

Usuário solicitou reorganização profissional, menos poluição visual, tema escuro e barras de ajuste. Componentes em gui_restoration_layout.py: árvore de cinco categorias, 20 ferramentas, ícones vetoriais locais, controles deslizantes sincronizados com campos numéricos editáveis sem setas, tema escuro limitado ao editor. Área central mantém comparação e zoom; painel direito redimensionável com abas Parâmetros e Máscaras (proteção e histórico), ações de prévia e aplicação fixas. Diagnóstico FFT, máscaras de tratamento e carimbo aparecem contextualmente. Valores e nomes de filtros preservados para compatibilidade de projetos; botão restaura parâmetros padrão. Quatro testes Qt novos aguardam execução Windows; total previsto 116 testes. A aprovação dos 112 testes da etapa anterior ainda não foi explicitamente confirmada. Sem mudanças no motor, dependências ou main. Homologação visual pendente; não há renderização Qt neste ambiente.

## Infraestrutura de IA local — etapa 25

Usuário confirmou funcionamento visual da prévia automática e da seção Configurações > IA fotográfica. Preferências individuais via QSettings (ArchivIA/Standard), desabilitadas inicialmente: diretório absoluto dos pesos, executável Python opcional e dispositivo auto/cuda/cpu. O painel informativo no editor consulta essas preferências sem alterar a sessão. ModelRegistry contém quatro especificações, mas nenhum provedor neural real registrado. AiJobRunner usa executor de uma thread, valida dimensões de entrada e saída e oferece cancelamento cooperativo. Limites iniciais de 8 MP de entrada e 32 MP de saída, fatores 2/4, não garantem compatibilidade de cada modelo. Sete testes sintéticos adicionados, total previsto 126 testes de restauração; execução Windows pendente. Não há download, inferência, teste CUDA ou execução do Python indicado nesta etapa. A preferência de dispositivo ainda não é consumida pelo executor. A sessão e o formato de projeto atuais exigem dimensões constantes; ampliação deve ser tratada separadamente antes de permitir aplicação ao histórico. Próxima etapa: diagnóstico do ambiente e dos pesos do Kandinsky, integração de provedor real e validação de saída em fluxo separado. Sem novas dependências ou alterações na main.
