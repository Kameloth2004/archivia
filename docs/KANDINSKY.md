# ArchivIA V2 — Kandinsky ImageSR 2.0

## Estado em 02/12/2026

Integração funcional homologada pelo usuário em Windows 10, Python 3.12,
RTX 3060 12 GB, com ambiente externo Kandinsky e pesos locais.
Branch: `feat/v2-kandinsky-provider-2026-12-01`.
Referência dos testes automatizados: `563ed73a6ecb98c8035fb0a906f95747e9a61104`.
Usuário informou aprovação da suíte completa e dos fatores 1x, 2x e 4x.
Não houve execução independente da suíte ou da GPU pelo assistente.

| Cenário | Resultado informado |
|---|---|
| Suíte unittest | Aprovada pelo usuário |
| 1x, foto 2872 × 2008 | Aproximadamente 3 min, sem travamento |
| 2x, mesma foto | Quase o dobro do tempo; exportação 5744 × 4016 (23,07 MP) |
| 4x, imagem menor | Aprovado pelo usuário; tempo menor, dimensões e tempo exatos não registrados |
| Sobreposição alternativa 10% / 50% | Disponível, não homologada isoladamente |
| Dois blocos por chamada | Não homologado em GPU; pode ser incompatível com pesos baked |

Capturas de monitoramento: repouso 861/12288 MiB, 44 °C; durante
processamento 11985/12288 MiB, 65 °C, 143 W e 100% de utilização.
São amostras, não máximos medidos. Margem de VRAM observada: 303 MiB.
Recomendação operacional neste equipamento: um bloco por chamada;
sobreposição padrão de 25%. Não considerar a aprovação dos fatores
uma aprovação de todas as combinações de parâmetros.

## Arquitetura

- `restoration_ai.py`: contratos de solicitação/resultado, registro e executor.
- `restoration_ai_preferences.py`: configurações locais do modelo.
- `restoration_ai_diagnostics.py`: validação do manifesto/pesos e diagnóstico do ambiente.
- `restoration_ai_kandinsky_provider.py`: subprocesso, cancelamento, validação de relatório e PNG.
- `restoration_ai_kandinsky_runner.py`: inferência no Python externo, fatores 1/2/4,
  criatividade 0–8, overlap e tile_batch_size; pesos locais.
- `restoration_ai_trace.py`: etapas e tempo, log da última execução.
- `restoration_ai_blend.py`: composição 1x e intensidade 0–100%.
- `restoration_ai_upscale.py`: saída ampliada, preservação de alfa e regiões protegidas.
- `gui_restoration.py`: configuração, progresso e integração do modo 1x.
- `gui_restoration_upscale.py`: janela independente, zoom e exportação assíncrona.
- `restoration_export.py`: exportação sem sobrescrita.
- `tests/test_restoration_ai_upscale.py`: contratos, limites, máscaras e exportação.

## Uso

1. Configurar pasta local dos pesos e executável Python do ambiente externo.
2. Abrir editor de restauração e IA fotográfica local.
3. Selecionar fator, criatividade, sobreposição e número de blocos.
4. Gerar prévia. Acompanhar etapa e cronômetro.
5. Em 1x, ajustar intensidade e aplicar ao histórico, se desejado.
6. Em 2x/4x, exportar pela janela independente. O resultado não integra
   o histórico de resolução fixa nem é armazenado no projeto .archivia.
   Para editar a ampliação posteriormente, abrir o arquivo exportado,
   observando o limite de entrada do editor.

Limites: 8 MP na entrada e 32 MP na saída, em milhões decimais de pixels.
Esses limites não garantem que todos os casos caibam na VRAM.
A foto de 2872 × 2008 excederia 32 MP em 4x.

O modo 1x preserva dimensões e permite composição com a entrada.
Em 2x/4x, pixels protegidos são replicados na nova escala sem alteração
neural; o alfa original é replicado. A ampliação é independente da sessão.
Não há controle de seed ou de tamanho de tile exposto nesta implementação.
O runner valida a assinatura do pipeline e restringe parâmetros incompatíveis.
Não há promessa de determinismo bit a bit entre dispositivos/versões.

## Diagnóstico

Log de etapas da última execução:
`%LOCALAPPDATA%/ArchivIA/logs/kandinsky-last.jsonl`.
O registro é substituído a cada execução e não inclui os pixels ou o
caminho da fotografia. O subprocesso usa PNGs temporários e recebe
configuração offline. O timeout padrão do subprocesso é de 1800 segundos;
não é um limite absoluto para todas as operações do editor.
Para observar a GPU: `nvidia-smi -l 2`.

Testes:
```bash
python -m unittest discover -s tests -v
```

## Encerramento do escopo principal

O usuário aprovou a inferência real dos três fatores em 02/12/2026.
A integração principal está concluída para prosseguir com outros modelos.
Não confundir aprimoramento de detalhes com remoção de danos físicos:
Kandinsky pode realçar grão, riscos e manchas existentes. O próximo
candidato a investigar é LaMa para reconstrução localizada com máscara,
sem alterar o contrato de histórico ou o provider Kandinsky.
Integração LaMa ainda não implementada nem homologada nesta etapa.

Pendências não bloqueantes: homologação isolada de sobreposições
alternativas, múltiplos blocos quando suportados, testes adicionais de
cancelamento/exportação em casos extremos, consolidação futura da branch.
Nenhum merge na main foi autorizado nesta etapa.
