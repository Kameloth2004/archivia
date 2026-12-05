# Big-LaMa — restauração localizada

## Ambiente homologado inicialmente

- Windows, RTX 3060 12 GiB, Python 3.12, PyTorch 2.11.0+cu128.
- Pesos locais: big-lama.pt; MD5 e3aa4aaa15225a33ec84f9f4bc47e500; SHA-256 344c77bbcb158f17dd143070d1e789f38a66c04202311ae3a258ef66667a9ea9.
- Ambiente Python independente, sem instalação automática ou download pelo aplicativo.
- Teste sintético de 512 × 512: 1,499 s de inferência independente, pico de 392,66 MiB alocados pelo PyTorch, pixels externos preservados.
- Homologação inicial pelo editor: recorte integral de 512 × 512, 28.654 pixels selecionados, carregamento 0,97 s, inferência 1,34 s, total informado 2,36 s. O quadrado foi removido, com pequenas irregularidades nas linhas reconstruídas.
- A homologação posterior incluiu seleção por similaridade de cor e harmonização local (ver abaixo). A regressão integral após essas entregas ainda precisa ser executada.

## Uso

Configurações > IA fotográfica > LaMa: habilitar, informar pasta de big-lama.pt e executável do Python externo, selecionar dispositivo e salvar.

No editor: IA local — modelos > LaMa > Voltar e marcar dano. A aba Máscaras reúne tratamento e proteção. Desenhar na imagem da direita (prévia). Selecionar Marcar ou Apagar e escolher mão livre, linha reta, retângulo ou elipse. Linha inteira continua disponível no modo de tratamento. Cada gesto geométrico confirmado gera uma operação no histórico, sem modificar a fotografia.

Voltar ao seletor de IA, escolher LaMa, configurar expansão (0–20 px), suavização interna (0–20 px), contexto (64, 128, 256 px ou integral) e gerar prévia. Ajustar intensidade antes de aplicar. Expansão e máscaras superiores a 50% requerem confirmação. Proteção e transparência têm prioridade; composição conserva pixels externos e alfa. A saída mantém as dimensões originais.

## Limitações e decisões

- Seleção geométrica independente do modelo; não é um novo filtro neural.
- O seletor separa parâmetros de Kandinsky e LaMa, lembrando a seleção durante a sessão. A janela de IA continua existente; LaMa ainda reutiliza o filtro de danos para ativar a edição de máscara.
- A seleção por cor foi acrescentada posteriormente; polígono ainda não integra esta entrega.
- Os campos numéricos compartilhados receberam contraste explícito, largura maior e setas. A exibição dos controles numéricos foi confirmada durante a homologação no Windows.
- O limite de entrada de 8 MP não garante que qualquer imagem caiba na VRAM.
- Regiões ocultas não podem ser recuperadas fielmente; a reconstrução é uma estimativa.
- Não houve merge na main nem na branch Kandinsky.

## Testes

`python -m unittest discover -s tests -p "test_restoration_geometry.py" -v`

`python -m unittest discover -s tests -v`

Validar manualmente seleção e apagamento de cada forma, undo/redo, proteção, campos numéricos e alternância entre modelos. Repetir a imagem sintética com retângulo e contexto integral; depois testar fotografias reais.

## Seleção por similaridade de cor

Na aba Máscaras, selecione Marcar ou Apagar e a forma Selecionar por cor. Ajuste a tolerância RGB (0–255, padrão 24), o raio de busca (1–512 px, padrão 64) e a opção de pixels conectados ou semelhantes no raio. O clique fornece a cor de referência fixa. A distância é euclidiana em RGB; a modalidade conectada utiliza conectividade de quatro vizinhos. A seleção exclui pixels transparentes e respeita as exclusões de tratamento. Cada clique gera uma operação no histórico da máscara; alterar parâmetros não recalcula automaticamente seleções anteriores.

## Harmonização local pós-LaMa

Implementação: `src/archivia/restoration_ai_harmonize.py`; controles e composição em `gui_restoration.py`. Disponível somente enquanto a prévia LaMa está ativa, antes de Aplicar filtro. O painel fica acima das imagens, abaixo de Intensidade IA.

1. Gere a prévia LaMa com a máscara de tratamento revisada.
2. Marque Harmonização local (desabilitada por padrão).
3. Ajuste intensidade (0–100%, padrão 80%), raio de referência (1–32 px, padrão 8) e os canais Luminosidade e Cor (ambos ativos por padrão).
4. Clique em Atualizar harmonização. Compare antes de aplicar. Para desligar a correção, desmarque e atualize novamente.

O motor estima um deslocamento mediano no espaço Lab por componente conectado, comparando o anel de pixels originais fora da máscara à borda interna da reconstrução neural. Limites do deslocamento antes da intensidade: L ±15, a/b ±12. A proteção é excluída da amostragem; a máscara efetiva LaMa já exclui proteção e transparência. O canal alfa e os pixels externos à máscara são preservados. A saída neural original em cache é reutilizada a cada atualização, evitando acúmulo de ajustes e nova inferência. Intensidade IA e suavização interna são aplicadas na composição. O histórico registra os parâmetros e contagens de regiões corrigidas/ignoradas.

Limites: entrada até 8 MP; componentes acima de 65.536 pixels e referências com menos de oito pixels são ignorados. Acima de 4.096 componentes, a harmonização inteira é ignorada antes da alocação das estatísticas por componente. O orçamento cumulativo das áreas de referência é 32 milhões de pixels; ao atingir o limite, as regiões restantes conservam a reconstrução neural. A referência pode conter dominantes cromáticas, linhas e sujeira: o método não recupera a cor verdadeira da fotografia, e pequenos resíduos avermelhados foram observados na homologação. Testar intensidade, raio e canais separadamente; correção cromática global é uma etapa distinta.

### Validação

- Motor: 11 testes aprovados no Windows, 0,185 s, sem falhas ou skips.
- Interface: seis testes aprovados, segundo retorno do usuário; usam controles Qt reais, imagens sintéticas e despacho simulado, sem inferência.
- Fotografia real: reconstrução localizada e harmonização aprovadas funcionalmente; o usuário salvou cópia para comparação posterior. Permanecem alguns pontos avermelhados e danos fora da seleção. Não houve comparação controlada de qualidade nem medição de tempo da harmonização isolada.
- Referências de implementação: 2208939 (limite de fragmentação), 3de3f26 (testes do motor), 8b9ef19 (testes da interface).

```bash
python -m unittest discover -s tests -p "test_restoration_ai_harmonize.py" -v
python -m unittest discover -s tests -p "test_gui_restoration_harmony.py" -v
python -m unittest discover -s tests -v
```

Regressão geral confirmada pelo usuário no Windows: `Ran 568 tests in 32.083s — OK (skipped=3)`. Foram 565 testes aprovados e três ignorados, sem falhas ou erros; o resumo não identifica os motivos dos skips. Homologação funcional encerrada, sem merge. A próxima frente proposta é a revisão dos filtros de linhas horizontais, incluindo diagnóstico e usabilidade; nenhum merge ou alteração desses filtros foi realizado nesta etapa.
