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
| Voz (narração) | ElevenLabs (voz "Beto", `eleven_multilingual_v2`) | ver `producao/teste-15s/LEIAME.md` |
| Imagem, se necessário | Gemini | `apis/gemini.py` |

- `checar_apis.py` testa as chaves sem gastar créditos.
- Os modelos do Gemini podem ser trocados no `.env`.

## Regras

- As chaves ficam só no `.env`, que está no `.gitignore`. **Nunca** leia, imprima, copie ou faça commit do `.env`, nem cole chaves no chat.
- Para inserir ou trocar uma chave, use uma janela local com o campo oculto (`•••`) que grave direto no `.env`.
- Ferramentas locais disponíveis: `ffmpeg` e `yt-dlp`.
- Responda em português.

## Estado em 17/12/2026

- **ElevenLabs:** a chave funciona (plano Creator). Voz e trilha testadas e funcionando no teste de 15 s.
- **Whisper:** a chave funciona.
- **Gemini:** a chave funciona. Imagem testada em 17/12/2026 com `gemini-2.5-flash-image` (ver `producao/teste-imagem/`): sai 1024x1024 ou, com formato 9:16, 768x1344. O fundo pedido como `#0B0B0B` sai quase preto (`#030303`), e as cores de marca não saem exatas. Com `gemini-3-pro-image` (`GEMINI_IMAGE_MODEL`) o fundo e as cores saem quase exatos (fundo `#0C0C0C`, magenta perto de `#D6006E`), e com `GEMINI_IMAGE_SIZE=2K` a imagem 9:16 sai em 1536x2752 (JPEG), acima de 1080x1920. Para peças finais, usar o modelo pro com 2K. Também há `gemini-3.1-flash-image` e `gemini-3.1-flash-lite-image`, não testados.
- **Voz:** decidido em 17/12/2026: a narração é feita no ElevenLabs (voz "Beto", pt-BR). A voz do Gemini não funciona nesta conta.
- **Skills:** há 32 skills de animação em `.claude/skills`, copiadas do repositório Victor1Paim.
- **Referências:** a pasta `referencias/` existe, mas nenhum vídeo chegou ainda.
- **Primeiro teste:** `producao/teste-15s/` (motion de 15 s no guia `estilo/motion-sva.md`, montado a partir do segundo cérebro do Método SVA).

## Fluxo para cada vídeo de referência

1. Colocar o vídeo em `referencias/<nome>/` (ou baixar com `yt-dlp`).
2. **Cortes de cena:** `ffmpeg` com `select='gt(scene,0.3)'` para obter o tempo de cada corte e a duração média dos planos.
3. **Quadros-chave:** extrair um quadro por plano para analisar paleta, composição e tipografia.
4. **Áudio:** separar com `ffmpeg` e transcrever com `apis/whisper.py` (tempo por palavra). Com isso, medir palavras por minuto, pausas e onde os cortes caem em relação à fala.
5. **Guia de estilo:** registrar os números e as regras em `estilo/<nome>.md` (ritmo, duração dos planos, transições, paleta, tipografia, tipo de trilha).
6. **Produção:** gerar voz, imagens e trilha seguindo o guia e montar o vídeo. Depois, comparar o tempo dos cortes e da fala com o da referência.

## Próximos passos

1. Receber os vídeos de referência e seguir o fluxo acima.
