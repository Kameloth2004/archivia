# Big-LaMa — restauração localizada

## Ambiente homologado inicialmente

- Windows, RTX 3060 12 GiB, Python 3.12, PyTorch 2.11.0+cu128.
- Pesos locais: big-lama.pt; MD5 e3aa4aaa15225a33ec84f9f4bc47e500; SHA-256 344c77bbcb158f17dd143070d1e789f38a66c04202311ae3a258ef66667a9ea9.
- Ambiente Python independente, sem instalação automática ou download pelo aplicativo.
- Teste sintético de 512 × 512: 1,499 s de inferência independente, pico de 392,66 MiB alocados pelo PyTorch, pixels externos preservados.
- Homologação inicial pelo editor: recorte integral de 512 × 512, 28.654 pixels selecionados, carregamento 0,97 s, inferência 1,34 s, total informado 2,36 s. O quadrado foi removido, com pequenas irregularidades nas linhas reconstruídas.
- Usuário relatou aprovação da suíte anterior às alterações geométricas; os novos testes ainda precisam ser executados.

## Uso

Configurações > IA fotográfica > LaMa: habilitar, informar pasta de big-lama.pt e executável do Python externo, selecionar dispositivo e salvar.

No editor: IA local — modelos > LaMa > Voltar e marcar dano. A aba Máscaras reúne tratamento e proteção. Desenhar na imagem da direita (prévia). Selecionar Marcar ou Apagar e escolher mão livre, linha reta, retângulo ou elipse. Linha inteira continua disponível no modo de tratamento. Cada gesto geométrico confirmado gera uma operação no histórico, sem modificar a fotografia.

Voltar ao seletor de IA, escolher LaMa, configurar expansão (0–20 px), suavização interna (0–20 px), contexto (64, 128, 256 px ou integral) e gerar prévia. Ajustar intensidade antes de aplicar. Expansão e máscaras superiores a 50% requerem confirmação. Proteção e transparência têm prioridade; composição conserva pixels externos e alfa. A saída mantém as dimensões originais.

## Limitações e decisões

- Seleção geométrica independente do modelo; não é um novo filtro neural.
- O seletor separa parâmetros de Kandinsky e LaMa, lembrando a seleção durante a sessão. A janela de IA continua existente; LaMa ainda reutiliza o filtro de danos para ativar a edição de máscara.
- Polígono e seleção por cor não fazem parte desta entrega.
- Os campos numéricos compartilhados receberam contraste explícito, largura maior e setas. Renderização no Windows precisa de confirmação visual.
- O limite de entrada de 8 MP não garante que qualquer imagem caiba na VRAM.
- Regiões ocultas não podem ser recuperadas fielmente; a reconstrução é uma estimativa.
- Não houve merge na main nem na branch Kandinsky.

## Testes

`python -m unittest discover -s tests -p "test_restoration_geometry.py" -v`

`python -m unittest discover -s tests -v`

Validar manualmente seleção e apagamento de cada forma, undo/redo, proteção, campos numéricos e alternância entre modelos. Repetir a imagem sintética com retângulo e contexto integral; depois testar fotografias reais.
