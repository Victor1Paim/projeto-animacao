# Fim da escala 6x1: o que muda (26,4 s)

Segue o guia `estilo/motion-sva.md`. 7 telas, uma ideia por tela.

| Arquivo | O que é |
|---|---|
| `escala-6x1.mp4` | vídeo final, 1080x1920, 30 fps, 26,4 s |
| `roteiro.txt` | narração (números por extenso para a voz) |
| `voz.mp3` | ElevenLabs, voz "Beto", 24,8 s |
| `trilha.mp3` | ElevenLabs Music, 27 s, piano calmo |
| `palavras.json` | tempos do Whisper (+0,4 s); "rolerite" corrigido para "holerite" na legenda |
| `motion.html` | o motion em canvas |
| `mixagem.py` | mistura de voz, trilha e efeitos |

## Som: a fala sempre por cima
- Voz nivelada a -16 LUFS.
- Trilha a -25 LUFS e com sidechain: abaixa sozinha enquanto há fala. Resultado: -36,9 LUFS, cerca de 21 dB abaixo da voz.
- Efeitos sonoros (12 toques curtos) com pico momentâneo de -36 LUFS, cerca de 20 dB abaixo da voz.
- Final: -14,2 LUFS integrado, pico -2,8 dBFS.

## Conferência
- 1080x1920, 30 fps, H.264, 26,4 s.
- freezedetect (1,5 s): nenhum trecho parado.
- A transcrição do vídeo final bate com o roteiro. A única diferença é "holerite", que o Whisper ouve como "rolerite": é erro de leitura do Whisper, e a legenda usa a palavra certa.

## Fontes dos fatos
Emenda Constitucional 141/2026: jornada máxima de 44 h para 42 h em dezembro de 2026 e 40 h em dezembro de 2027, duas folgas remuneradas, sem redução de salário. Consultado em 17/12/2026 em [Senado Verifica](https://www12.senado.leg.br/verifica/materias-especiais/2026/escala-5x2-tera-transicao-gradual-sem-reducao-salarial) e [CNN Brasil](https://www.cnnbrasil.com.br/economia/money/macroeconomia/jornada-descanso-e-remuneracao-entenda-ponto-a-ponto-da-escala-5x2/), pela busca. A página do Senado não abriu nesta sessão (rede bloqueada). As fontes divergem no dia exato (15 ou 16/12), por isso o roteiro não cita o dia.
