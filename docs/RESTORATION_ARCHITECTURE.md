# Arquitetura de restauração inteligente — v1

## Diretriz

Processamento local, sem servidores externos, sem download automático de modelos, sem GPU obrigatória para o fluxo clássico. Priorizar NumPy/OpenCV já presentes no extra restoration, processamento em blocos, limites explícitos e operação supervisionada. IA é opcional e depende de configuração e disponibilidade do hardware. Compatibilidade e tempos em máquinas de entrada ainda precisam ser medidos; não há requisito mínimo novo de GPU.

## Fluxo

1. Diagnosticar e sugerir um tratamento conforme o tipo de dano; evidência insuficiente deve ser informada, sem forçar uma seleção.
2. Delimitar regiões afetadas e referências, respeitando transparência e proteção.
3. Priorizar atenuação clássica quando o conteúdo subjacente está presente; interpolação contextual e inpainting clássico quando há informação perdida localizada. Permitir alternativas independentes.
4. LaMa e outros modelos locais são recursos explícitos opcionais para casos complexos. Nunca executar inferência ou instalar pesos automaticamente por falta de evidência.
5. Harmonização e avaliação residual quando pertinentes. Redução de frequência não é medida de fidelidade visual.
6. Comparar original/estado atual e prévia; ajustar ou descartar. Aplicar em memória somente com confirmação, manter undo/redo e preservar arquivo de origem.

## Primeiro caso: linhas periódicas

Diagnóstico regional, correção espectral e medição residual já implementados e 36 testes específicos relatados aprovados em Windows. Na fotografia real, diagnóstico visualizado: 23,44 px, amplitude 6,09, suporte 100%, coerência exibida 1,00, largura estimada 3,3 px, polaridade clara. Prévia de 75% e 100% reduz linhas claras, mas permanecem faixas acinzentadas/escuras; a captura não permite ler a métrica residual. Não considerar correção definitivamente homologada.

A correção espectral atual compartilha o deslocamento RGB, não restaura pixels perdidos. O novo caminho contextual será separado e comparável ao atual:

- Propor máscara periódica a partir da fase, largura e regiões com suporte. Reconhecer que largura espectral não é largura física; confirmar visualmente localização. Não inferir uma faixa estreita quando a polaridade ou largura não forem sustentadas.
- Separar a geometria provável do dano da máscara efetiva de escrita (proteção e alfa). A geometria também deve ser excluída das referências para evitar copiar dano protegido.
- Reconstruir faixas estreitas em RGB por contexto acima/abaixo, considerando continuidade de bordas e alternativas direcionais. Não preencher por referência inválida; nunca modificar fora da máscara efetiva. Não propagar pixels recém-reconstruídos como referência da mesma operação.
- Comparar atenuação, reconstrução e eventualmente modo híbrido. No híbrido, conservar a detecção da entrada original, evitar amplificar correções sucessivas, medir resíduos em relação à mesma entrada.
- Automatizar largura, alinhamento e parâmetros de partida quando sustentados; permitir revisão de máscara, largura/margem, intensidade e escolha de método. Manter controles avançados opcionais. Não prometer preservação perfeita de olhos, cabelo ou textura.

A interpolação manual existente tem limite global de 10% de máscara e largura de até 12 px. Para 3,3 px a cada 23,44 px, a cobertura geométrica estimada é ~14%; manter a proteção anterior e desenvolver tratamento periódico específico, com limites próprios e revisão obrigatória. A cobertura é uma estimativa, não uma medida da máscara real.

## Plano incremental

1. Máscara automática proposta (sem escrever pixels), testes sintéticos e revisão visual.
2. Reconstrução contextual CPU com limites de cobertura/largura, referências válidas e preservação de bordas; testar gradientes, contornos diagonais, cores, textura, proteção, alfa e memória.
3. Integrar visualização da máscara e escolha de método ao editor; medir resíduos antes/depois. Prévia e aprovação obrigatórias.
4. Homologar na fotografia real e outras imagens; medir tempo e consumo de RAM em configurações diferentes. Refinar limiares e usabilidade.
5. Avaliar uso opcional de LaMa somente em regiões que precisem de reconstrução complexa.
6. Reutilizar o fluxo para poeira, riscos e demais danos. Não automatizar aplicação de alterações irreversíveis.

Sem novas dependências nesta etapa. Sem merge na main. Os modos contextual/híbrido e a seleção automática geral de estratégia ainda são objetivos de desenvolvimento, não funcionalidades homologadas.
