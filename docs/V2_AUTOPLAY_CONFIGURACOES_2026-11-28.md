# ArchivIA V2 — Preferência global de reprodução automática

**Data:** 28/11/2026  
**Branch:** `feat/v2-media-autoplay-setting-2026-11-28`  
**Base:** `feat/v2-audio-thumbnails-2026-11-28` (PR #12), dependente dos PRs #11, #9, #8 e #7.

## Objetivo e decisão

A opção **“Reproduzir áudios e vídeos automaticamente ao abrir no visualizador”** fica exclusivamente na aba **Configurações**, no grupo **Preferências de reprodução**, e não ocupa espaço no player nem no painel principal.

- Padrão: **desabilitada**, por segurança e previsibilidade.
- Quando habilitada: ao abrir **explicitamente** um arquivo de áudio ou vídeo, `LocalVideoPlayer.open_local()` chama `QMediaPlayer.play()` após `setSource`.
- Quando desabilitada: o arquivo fica pronto e aguarda clique no botão Play.
- A preferência aplica-se também à navegação entre arquivos multimídia enquanto a janela do visualizador está aberta.
- Apenas as miniaturas em segundo plano permanecem sem áudio e sem autoplay; sua extração já utiliza serviço independente.
- Nenhuma informação da pasta ou arquivo pessoal é persistida; salva-se somente um booleano.
- O player continua com Play, Pause, Parar, avanço/retrocesso de 10 segundos e volume.

## Persistência e módulos

O aplicativo já utiliza `QSettings(IniFormat, UserScope, "ArchivIA", "Standard")` para o formato de datas.

Novo `src/archivia/media_preferences.py` centraliza a chave `media/autoplay` e sua conversão defensiva, evitando que valores inválidos habilitem reprodução.

`gui.py` cria `QCheckBox` em **Configurações**, carrega a opção existente e salva imediatamente em `QSettings` quando alterada.

`gui_video.py` lê a preferência no momento de abrir o arquivo; não modifica o comportamento de `release()`, `seek_relative()` ou dos demais controles. Mantém a API `LocalVideoPlayer` para compatibilidade.

## Verificações

- Novo `tests/test_media_autoplay_v2.py`: testes de padrão desligado, persistência, valores inválidos, reprodução manual, reprodução automática de MP3 e MP4 e `release()` sem nova execução.
- Testes preexistentes `test_gui_audio_v2.py` e `test_gui_video_v2.py` passam a isolar a preferência persistente durante cada teste. Isso evita dependência da configuração privada do computador onde são executados.

## Homologação Windows

```bash
git fetch origin feat/v2-media-autoplay-setting-2026-11-28
git switch -c feat/v2-media-autoplay-setting-2026-11-28 FETCH_HEAD
python -m unittest discover -s tests -p "test_media_autoplay_v2.py" -v
python -m unittest discover -s tests -p "test_gui_audio_v2.py" -v
python -m unittest discover -s tests -p "test_gui_video_v2.py" -v
python -m unittest discover -s tests -v
```

Teste manual: marcar a caixa em Configurações, abrir um MP3 e um MP4 e verificar Play automático; fechar e reabrir aplicativo para confirmar persistência; desmarcar, repetir e verificar que o arquivo aguarda Play. Testar navegação próximo/anterior e garantir ausência de áudio nas miniaturas.

**Pendente homologação real no Windows.** PR não deve ser integrado antes dos testes nem fora da ordem de dependências.
