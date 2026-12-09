# Orientações para desenvolvimento do ArchivIA

Antes de alterar código, consulte `docs/code-map/SOURCE_COMMIT.txt` na branch de trabalho. O mapa é um retrato estático, não a fonte de verdade. Compare os arquivos relevantes com o commit registrado (por exemplo, `git diff <commit> HEAD -- src/archivia tests scripts`, ou SHA dos blobs pelo GitHub). Se houve mudanças, confira também o código novo e não use números de linha antigos como definitivos.

- Localize módulos em `docs/code-map/INDEX.md` quando necessário.
- Consulte os cartões em `docs/code-map/src/` e `docs/code-map/tests/` e os índices `docs/code-map/dependencies/<caminho-do-fonte>.md`. Priorize arquivos específicos; não carregue `wiring.json` integralmente sem necessidade.
- Confira chamadas de entrada/saída, assinaturas e testes; relações inferidas e importações não resolvidas requerem verificação no código. Chamadas dinâmicas e conexões Qt podem não aparecer.
- Leia o código real e o contexto suficiente antes de editar; leia o arquivo integral se a alteração exigir. Não trate o mapa como prova de comportamento.
- Preserve testes e mocks em `tests/`; documente decisões e limitações. Não altere a main nem faça merge sem autorização.
- Não altere manualmente os arquivos gerados em `docs/code-map/`. Use o exportador. Não versione `graft/`, catálogos ou dados pessoais.

Procedimento de geração, publicação, automação e benchmark: [docs/CODE_MAP.md](docs/CODE_MAP.md).
