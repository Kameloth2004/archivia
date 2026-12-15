# V3 — Bloco A

Inventário recursivo opcional, filtros de data UTC, nome e ordenação, origens consolidadas e duplicidades SHA-256 com limites explícitos. Descoberta de modelos via Ollama local, sem proxy nem redirecionamento. Agente permanece restrito a consulta de catálogo.

Organização: sessão temporária e plano Python, seleção paginada, movimentos unitários, lote de até 20, fila de até 10.000 e resolução de conflitos por conteúdo diferente. Digitar confirmação explícita e usar token de uso único. Reutiliza executores existentes; plano incompleto não executa, e cada tentativa exige novo plano. A fila pode parar entre arquivos, sem rollback. Histórico local separado registra intenção antes do executor e resultado depois; registro iniciado sem resultado não comprova conclusão. Não sobrescreve o destino. Não executa a partir do chat. Caminhos são selecionados em tempo de execução.

Testes usam exclusivamente diretórios temporários e descoberta Ollama simulada. A validação de interface, desempenho e volumes reais permanece necessária.
