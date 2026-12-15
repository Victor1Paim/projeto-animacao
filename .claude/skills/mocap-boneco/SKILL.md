---
name: mocap-boneco
description: Transformar um vídeo comum (celular/webcam) de uma pessoa atuando em animação do boneco de blocos do Blender (blender/boneco.py). Use quando um plano precisa de gesto ou atuação natural (reação, apontar, cair, tremer, comemorar, lutar) que seria trabalhoso animar à mão. Baseado no FreeMoCap (captura sem marcadores); aqui usa o MediaPipe, o mesmo detector de pose, porque roda só em CPU.
---

# Mocap → boneco de blocos

## Quando usar
- Planos de reação e gesto em close ou plano médio, em que a atuação faz diferença.
- **Não** usar em planos rápidos de 1 s em que um gesto simples com `blender/curvas.py` resolve.

## Gravação (instruir o dono do projeto)
1. Celular parado, na horizontal ou vertical, corpo inteiro no quadro, boa luz e fundo limpo.
2. Uma ação por vídeo, de 2 a 6 s, exagerada como em desenho animado.
3. Mandar o arquivo para `referencias/mocap/<acao>.mp4`. Nada desse vídeo aparece no Short; ele serve só para extrair o movimento.

## Pipeline
1. **Instalar (uma vez):** `pip install mediapipe opencv-python-headless numpy`.
2. **Extrair poses:** rodar o MediaPipe Pose em cada quadro e salvar os 33 pontos 3D (world landmarks) por quadro em JSON (`output/mocap/<acao>.json`).
3. **Suavizar:** aplicar um filtro (média móvel de 3 a 5 quadros) para tirar a tremedeira.
4. **Converter para o boneco.** O boneco tem só 6 juntas (`tronco`, `cabeca`, `braco_e/d`, `perna_e/d` em `blender/boneco.py`):
   - braço: ângulo do vetor ombro→punho em relação ao tronco → `rotation_euler` X (frente/trás) e Y (abrir/fechar) do pivô do ombro;
   - perna: vetor quadril→tornozelo → rotação do pivô do quadril;
   - cabeça: orientação nariz/orelhas → rotação do pescoço;
   - tronco: inclinação ombros↔quadris e altura do quadril (agachar/pular) → `location.z` e rotação.
   Os blocos não dobram cotovelo nem joelho, então usar a direção do membro inteiro, como fazem os bonecos de blocos de jogo.
5. **Estilizar:** reduzir para cerca de 12 poses-chave por segundo, com interpolação constante ("animação em 2s"). Isso deixa o movimento duro e "de jogo", como nas referências. Exagerar os ângulos em 1,2x.
6. **Aplicar no Blender:** gravar keyframes no boneco a partir do quadro de início do plano. A expressão do rosto continua manual (`boneco.rosto(q, "assustado")`), sincronizada com o pico do gesto.
7. **Conferir:** renderizar uma prévia de 4 quadros (`SO_QUADROS=...`) antes do plano inteiro.

## Referências
- FreeMoCap: https://github.com/freemocap/freemocap (AGPL). Use o programa completo, com várias câmeras e exportação .blend, quando precisar de precisão de corpo inteiro. Ele roda no PC do dono do projeto, não aqui.
- Avaliação dos outros repositórios: `ferramentas/avaliacao_repos.md`.
