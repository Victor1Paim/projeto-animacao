# Projeto de Animação: ideia central

## Objetivo

Produzir vídeos animados que copiem e modelem o estilo de vídeos de referência enviados pelo dono do projeto. Isso inclui:

- estilo visual (traço, paleta, enquadramento, tipografia);
- tempo de voz (ritmo, pausas, ênfase);
- animação (movimento, easing, duração dos planos);
- transições (tipo, duração, onde caem no áudio);
- trilha e efeitos sonoros.

O trabalho segue três etapas: **analisar as referências → escrever um guia de estilo → produzir no mesmo padrão**.

## Papel de cada API

| Função | Serviço | Módulo |
|---|---|---|
| Trilha sonora | ElevenLabs (música) | `apis/elevenlabs_music.py` |
| Transcrição com tempo por palavra e por frase | OpenAI Whisper | `apis/whisper.py` |
| Voz (narração) e imagem, se necessário | Gemini | `apis/gemini.py` |

- `checar_apis.py` testa as chaves sem gastar créditos.
- Os modelos do Gemini podem ser trocados no `.env`.

## Regras

- As chaves ficam só no `.env`, que está no `.gitignore`. **Nunca** leia, imprima, copie ou faça commit do `.env`, nem cole chaves no chat.
- Para inserir ou trocar uma chave, use uma janela local com o campo oculto (`•••`) que grave direto no `.env`.
- Ferramentas locais disponíveis: `ffmpeg` e `yt-dlp`.
- Responda em português.

## Estado em 15/12/2026

- **ElevenLabs:** a chave funciona (plano Creator). A geração de trilha ainda não foi testada.
- **Whisper:** a chave funciona.
- **Gemini:** a chave funciona. A geração de imagem ainda não foi testada.
- **Voz do Gemini:** funciona e é a voz escolhida para o projeto. A falha antiga vinha da biblioteca `google-genai` 3.x, que usa a API `v1` por padrão; a voz só existe na `v1beta`, e `apis/gemini.py` já usa `v1beta`. Os modelos de voz (`gemini-2.5-flash-preview-tts`, `gemini-2.5-pro-preview-tts`) não aparecem na lista da conta, mas respondem pelo nome. Voz padrão (narrador do canal): **`Orus` agudo, estilo aventura infantil**. Instrução de estilo antes do texto: "Narre em português do Brasil como o narrador de um desenho de aventura infantil, empolgado e dramático, com suspense crescente e surpresa no final, ritmo rápido: ". Pós-processamento com ffmpeg: `asetrate=24000*1.1225,aresample=24000,atempo=1.08` (+2 semitons, cerca de 1,2x mais rápido), mais corte do silêncio no começo e no fim. A Kore foi descartada.
- **Sessões na nuvem:** as chaves vêm do ambiente, não do `.env`. Basta pôr um valor qualquer nas variáveis (ex.: `GEMINI_API_KEY=proxy-injected`).
- **Skills:** há 39 skills de animação (incluindo `mocap-boneco`, criada a partir do FreeMoCap) em `.claude/skills`. As do HyperFrames foram atualizadas e completadas a partir de heygen-com/hyperframes (commit 3a8ff7f), com 6 novas: remotion-to-hyperframes, slideshow, figma, agent-wrapped, oversized-cursor e changelog-video. FFmpeg e yt-dlp são programas, não skills; quem os usa são as skills `ffmpeg`, `video-edit` e `video-download`.
- **Referências:** a pasta `referencias/` existe, mas nenhum vídeo chegou ainda.

## Regras da voz (Gemini)

- O TTS do Gemini costuma criar **leves cortes** no áudio (palavras ou sílabas engolidas, emendas). Todo áudio gerado passa **sempre** pelo Whisper (`apis/whisper.py`) e é comparado palavra a palavra com o roteiro. Se faltar palavra ou houver salto de tempo estranho, gerar de novo aquele trecho.
- Gerar a narração em blocos curtos (1 a 3 frases) facilita refazer só o trecho com defeito.

## Curvas de animação

- Editor de curvas da casa (estilo After Effects): `ferramentas/editor_de_curvas.html`. O botão "Copiar chaves" gera um JSON.
- `blender/curvas.py` aplica no Blender os presets do editor (`pico` é o padrão da casa, `pico_suave`, `arranque`, `freio`, `geo`, `easy`, `estalo`, `passa`...) ou o JSON copiado (`animar_json`). Todo movimento de câmera e personagem usa essas curvas, nunca a interpolação padrão do Blender.

## Referências

- Vídeos locais em `referencias/<nome>/`.
- Novas referências chegam pela pasta do Google Drive: https://drive.google.com/drive/folders/134mG7St6oLK09x_xPlvOFSPwd9pfkhMk

## Fluxo para cada vídeo de referência

1. Colocar o vídeo em `referencias/<nome>/` (ou baixar com `yt-dlp`).
2. **Cortes de cena:** `ffmpeg` com `select='gt(scene,0.3)'` para obter o tempo de cada corte e a duração média dos planos.
3. **Quadros-chave:** extrair um quadro por plano para analisar paleta, composição e tipografia.
4. **Áudio:** separar com `ffmpeg` e transcrever com `apis/whisper.py` (tempo por palavra). Com isso, medir palavras por minuto, pausas e onde os cortes caem em relação à fala.
5. **Guia de estilo:** registrar os números e as regras em `estilo/<nome>.md` (ritmo, duração dos planos, transições, paleta, tipografia, tipo de trilha).
6. **Produção:** gerar voz, imagens e trilha seguindo o guia e montar o vídeo. Depois, comparar o tempo dos cortes e da fala com o da referência.

## Próximos passos

1. Escolher a voz do Gemini (nome) e o modelo (flash ou pro) ouvindo testes.
2. Testar a geração de imagem do Gemini e a de trilha do ElevenLabs.
3. Receber os vídeos de referência e seguir o fluxo acima.
