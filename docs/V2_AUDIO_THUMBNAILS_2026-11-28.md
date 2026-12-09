# ArchivIA V2 — Miniaturas de áudio na Biblioteca (Etapa 2)

**Data:** 28/11/2026. **Base:** `feat/v2-unified-audio-player-2026-11-28` (PR #11), que depende dos PRs #7–#9. **Status:** aguardando testes Windows.

## Requisitos atendidos

1. O Explorador reconhece os tipos de áudio conforme `inventory.EXTENSIONS["audio"]` e reutiliza `AUDIO_EXTENSIONS` do player.
2. Em `src/archivia/audio_artwork.py`, `read_audio_artwork()` procura capa incorporada usando **Mutagen opcional**. Entende quadros ID3 APIC/PIC (MP3/WAV/AIFF, conforme suporte), blocos `pictures` FLAC, `covr` MP4/M4A e comentários `METADATA_BLOCK_PICTURE` OGG/Opus quando disponibilizados pelo Mutagen.
3. Prioriza capa frontal (`picture.type == 3`). Se não houver capa válida ou o decoder não for suportado, usa `src/archivia/audio_thumbnails.py` para desenhar ícone musical em QImage.
4. A leitura trabalha em `_AudioThumbnailTask(QRunnable)`, **fora da thread GUI**, com verificação de raiz, componentes de caminho sem links/junctions, tamanho e mtime_ns antes e depois.
5. Reutiliza a infraestrutura `_ThumbnailEvents`, cache LRU de `QIcon` (limite 128) e tokens de geração do Explorador; `QPixmap` continua sendo criado apenas na thread da interface.
6. A leitura é somente de metadados; **não executa Play, não muda tags e não grava arquivos**.

## Restrições defensivas

- Máximo de **8 MiB por capa** e **24 milhões de pixels** da imagem declarada, com saída pequena (128 px); materiais sem imagem válida não interrompem o Explorador.
- Backend de imagem: `QImageReader` (Qt). Se o formato interno da capa não for suportado pela instalação, aparece ícone musical.
- Mutagen é opcional; sem instalação, todas as faixas terão o ícone musical padrão. **Não requer rede em tempo de uso.**
- O limite por capa protege a UI contra metadados hostis, mas algumas tags grandes ainda exigem leitura inicial pelo Mutagen; validar coleções reais.
- Não há gravação de cache em disco. Ao mudar de pasta, resultado de geração antiga é ignorado.

## Instalação opcional

No ambiente virtual Windows do ArchivIA, com a branch atualizada:

```bash
python -m pip install "mutagen>=1.47,<2"
```

Ou:

```bash
python -m pip install -e ".[gui,images,audio]"
```

## Arquivos alterados

- Novo `src/archivia/audio_artwork.py`: leitura de APIC, FLAC, M4A, OGG e decodificação limitada.
- Novo `src/archivia/audio_thumbnails.py`: fallback musical em QImage.
- Modificado `src/archivia/gui_explorer.py`: tarefa e agendamento de áudio.
- Modificado `pyproject.toml`: extra opcional `audio`.
- Novo `tests/test_audio_thumbnails_v2.py`: 10 cenários automatizados para capa, ícone padrão, ID3 simulado, geração, arquivo modificado e isolamento de geração.

## Testes de homologação

```bash
git fetch origin feat/v2-audio-thumbnails-2026-11-28
git switch -c feat/v2-audio-thumbnails-2026-11-28 FETCH_HEAD
python -m pip install "mutagen>=1.47,<2"
python -m unittest discover -s tests -p "test_audio_thumbnails_v2.py" -v
python -m unittest discover -s tests -p "test_gui_audio_v2.py" -v
python -m unittest discover -s tests -p "test_gui_explorer_v2.py" -v
python -m unittest discover -s tests -v
```

### Validação visual manual

Abrir a mesma Biblioteca com MP3s de capa frontal, arquivos sem capa e alguns FLAC/M4A. Verificar se as capas aparecem de forma nítida, se o placeholder musical é uniforme e se a navegação entre pastas não mistura miniaturas. Confirmar que os controles aprovados do player (PR #11) e os formatos AVIF/JFIF/vídeo permanecem funcionais.

**Não foi executado teste no Windows pelo assistente.** O PR deve permanecer em rascunho até homologação; não integrar fora da ordem das branches dependentes.
