# Guia de estilo: motion "uma ideia por tela"

Fonte: segundo cérebro do Método SVA, Fábrica de Vídeos, módulo 7 (aulas 195 a 200).
Primeiro uso: `producao/teste-15s/`.

## Quadro
- 1080x1920, 30 fps, H.264 com crf 19 ou menos.
- Área segura: x 70 a 940, y 250 a 1440. Centro horizontal do conteúdo em x 505.
- Fundo liso `#0B0B0B` com vinheta leve. Sem partícula, fumaça, grão, brilho ou neon.

## Três camadas fixas em toda tela
1. **Título** no topo: 2 a 4 palavras, Inter Black, 90 px ou mais. Uma palavra em magenta `#E6007A`.
2. **Elemento** no centro: um só, ocupando de 60 a 90% da largura (o celular 9:16 é exceção pela proporção).
3. **Legenda** embaixo: uma palavra, em caixa alta, que troca no início da palavra falada (tempo do Whisper). Ênfase em serifa itálica magenta. Ajuste automático até 850 px.

## Cor com função
Branco = texto · magenta = destaque · verde `#22C55E` = certo, ativo · vermelho `#EF4444` = erro, riscado. Nada além disso. No máximo 2 famílias de fonte.

## Movimento
- Um micro movimento por tela, de 0,5 a 2 s, com começo e fim (risco, carimbo, contador, barra enchendo, digitação, botão mudando de estado).
- O resto da tela fica parado. A câmera nunca se mexe.
- Entrada e saída das telas por desfoque de 0,22 s. Curva de saída exponencial, sem overshoot nem bounce.
- Posição e escala em decimal.
- O fim não congela: o último quadro ainda se mexe (cursor andando).

## Voz e som
- A voz manda no tempo. O roteiro é escrito para a duração.
- Toda troca de tela e de legenda sai da lista de palavras do Whisper.
- Um impacto curto por micro movimento. Trilha baixa sob a voz. Final em -14 LUFS.

## Checklist antes de mostrar
Folha de contato (1 quadro por segundo) · freezedetect sem tela parada acima de 1,5 s · transcrição do final igual ao roteiro · ffprobe 30 fps, 1080x1920, H.264 · LUFS integrado perto de -14.
