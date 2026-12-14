# ArchivIA V2 — Beta 1

Preparação em 14/12/2026. Identificador PEP 440: 2.0.0b1. Candidata a congelamento, não distribuição estável.

## Escopo
- Biblioteca local, inventário, consultas, agente Ollama e organização supervisionada: contratos existentes preservados.
- Explorador multimídia, editor de imagens, provedores locais Kandinsky/LaMa e motor C++17/pybind11, incluindo Wave Batch.
- Diagnósticos fotométricos e mapa residual somente leitura. Refinamento seletivo do perfil completo arquivado na branch feat/v2-adaptive-photometric-restoration, sem caminho de produção na beta.
- Documentação histórica preservada em [archive](archive/README.md); não mesclar código divergente da main.

## Validação
Run [2](https://github.com/Kameloth2004/archivia/actions/runs/49340249430): Windows 723 descobertos, 721 aprovados, 2 ignorados (Torch); Ubuntu 723 descobertos, 587 aprovados, 136 ignorados (Qt e Torch). Ambos sem falhas e extensão nativa compilada. Cobertura Linux insuficiente: workflow atualizado para exigir imports Qt e instalar bibliotecas do sistema. Resultados anteriores não homologam o novo HEAD.

Antes de congelar: exigir sucesso da suíte Windows/Linux no candidato, revisar skips, atualizar mapas estruturais após merge. Inferência real com modelos locais, GPU e aparência desktop continuam sujeitos à homologação local; CI offscreen não comprova esses aspectos.

## V3
Preservar V2 e main. Desenvolver Qt Quick/QML em branch independente, reaproveitando lógica Python e motor C++; não duplicar serviços nem alterar contratos de autorização. Primeiro protótipo visual isolado, depois integração incremental.
