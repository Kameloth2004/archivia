# ArchivIA V2 — Player unificado de áudio e vídeo (Etapa 1)

**Data:** 28/11/2026. **Branch:** `feat/v2-unified-audio-player-2026-11-28`, derivada da branch do PR #9, preservando as alterações anteriores dos PRs #7 e #8.

## Objetivo

Reutilizar `QMediaPlayer` e `QAudioOutput` do reprodutor de vídeo para tocar áudio no visualizador, sem outro backend de reprodução, sem autoplay e sem modificar arquivos. O contrato de `LocalVideoPlayer` foi mantido para compatibilidade com módulos e testes existentes.

## Implementação

- `gui_video.py`: `AUDIO_EXTENSIONS`, `VIDEO_EXTENSIONS`, `MEDIA_EXTENSIONS` baseadas no inventário `inventory.EXTENSIONS`.
- O player seleciona `QVideoWidget` para vídeo ou superfície de áudio para MP3, WAV, FLAC, M4A e demais extensões do inventário; suporte de codec efetivo depende da instalação local do Qt/FFmpeg.
- Superfície de áudio mostra título e símbolo musical. Quando o backend Qt disponibiliza `QMediaMetaData.Key.CoverArtImage`, exibe a capa na área de áudio, sem criar outro processo de varredura nem alterar a mídia.
- Controles redesenhados: botões compactos com ícones Qt (Play, Pause, Parar, ±10s), hover, slider integrado de progresso, volume, mute, tempos, nome acessível e tooltips.
- `gui_viewer.py` utiliza o mesmo player para extensões de áudio e vídeo, validando o arquivo com `verified_file` antes da abertura, e mantém a liberação da fonte ao navegar ou fechar.
- `open_local()` define somente a origem; não executa `play()`. `release()` continua limpando a fonte e o estado, inclusive a capa anterior.
- Metadados técnicos continuam sob clique explícito no visualizador; a capa Qt é metadado multimídia recebido do próprio player durante a abertura.
- Testes adicionais em `tests/test_gui_audio_v2.py` cobrem formatos, ausência de autoplay, modo áudio/vídeo, reset de capa, controles e navegação.

## Limitações

1. **Miniaturas de áudio no Explorador ainda não foram implementadas.** São a Etapa 2, separada, com cache, ícone musical ou capa embutida.
2. Alguns arquivos podem não disponibilizar `CoverArtImage` no backend Qt; a superfície exibe o símbolo musical. Um futuro `audio_artwork.py` com Mutagen poderá ampliar a cobertura.
3. Não foram realizados testes reais de codec/áudio/Qt no ambiente Windows do usuário por esta implementação. O PR permanece draft.
4. Não foi criado visualizador independente nem mecanismo de transcodificação, download, edição de metadados ou acesso remoto.

## Homologação Windows (ambiente virtual existente)

```bash
git fetch origin feat/v2-unified-audio-player-2026-11-28
git switch -c feat/v2-unified-audio-player-2026-11-28 FETCH_HEAD
python -m unittest discover -s tests -p "test_gui_audio_v2.py" -v
python -m unittest discover -s tests -p "test_gui_video_v2.py" -v
python -m unittest discover -s tests -v
```

Verificar no Explorador que arquivos MP3/FLAC/M4A abrem o player, iniciam **parados**, exibem capa se o backend a fornecer, reproduzem após Play, fazem Pause, Parar, ±10 s, mudam volume e liberam mídia ao navegar. Repetir os mesmos controles em MP4. Verificar ausência de regressões de miniaturas AVIF/JFIF/vídeo. **Não fazer merge antes da homologação.**

## Próxima etapa

Implementar `audio_artwork.py` + `audio_thumbnails.py`, extração de capa sob demanda (Qt/Mutagen), fallback visual e cache LRU com controle de memória. Não realizar transcodificação nem escrever imagens no disco.
