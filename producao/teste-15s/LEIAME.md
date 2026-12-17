# Teste de 15 s: "uma ideia por tela"

Segue o guia `estilo/motion-sva.md`.

| Arquivo | O que é |
|---|---|
| `teste-15s.mp4` | vídeo final, 1080x1920, 30 fps, 15 s |
| `roteiro.txt` | texto da narração |
| `voz.mp3` | voz do ElevenLabs (voz "Beto", eleven_multilingual_v2), 13 s |
| `trilha.mp3` | trilha do ElevenLabs Music, 15 s |
| `voz.transcricao.json` / `palavras.json` | tempos por palavra do Whisper (palavras com +0,4 s de atraso da voz no vídeo) |
| `motion.html` | o motion em canvas; aberto no navegador, toca em loop |

## Conferência
- 1080x1920, 30 fps, H.264, 15,0 s.
- Loudness integrado: -13,6 LUFS.
- freezedetect (1,5 s): nenhuma tela parada.
- Transcrição do final igual ao roteiro, com uma diferença: o Whisper ouve "vai" entre "tela" e "ao mesmo tempo" tanto na voz isolada quanto no final. Vale ouvir esse trecho.

## Como renderizar de novo
Cada quadro sai de `render(t)` em `motion.html`. `producao/render_canvas.js` (Playwright) chama `render(i/30)` para cada quadro, envia o PNG para o ffmpeg e depois mistura voz, trilha (volume 0,16) e impactos sintetizados, com loudnorm em -14 LUFS.
