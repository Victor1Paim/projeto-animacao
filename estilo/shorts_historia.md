# Guia de estilo: Shorts de história animada ("Nesse mundo...")

Baseado em 3 exemplos e 1 tutorial (`referencias/`). Medições feitas com ffmpeg (cortes, volume) e Whisper (tempo por palavra). A descrição do áudio veio do Gemini e os tempos dela são aproximados.

## 1. Formato

| Item | Valor |
|---|---|
| Tela | Vertical 9:16, 720×1280 (produzir em 1080×1920), 30 fps |
| Duração | 60 a 90 s (exemplos: 58 s de história + 30 s de final, 91 s, 69 s) |
| Volume final | **-14 LUFS** integrado nos três |
| Fim | Corte seco, sem fade, para o vídeo voltar ao início (loop) |

## 2. Estrutura do roteiro

1. **Gancho em 1 frase, com a regra do mundo** (0 a 3 s): "Nesse mundo, o número na cabeça mostra a distância da sua alma gêmea." / "Quando uma criança faz 10 anos, ela ganha uma bênção de uma deusa." / "In this town, everybody is out partying, except me."
2. **Exemplos rápidos da regra** com outros personagens (3 a 15 s): a menina de 2 km, o cara de 5.000 km; o amigo do fogo nível B, a vizinha da água nível S.
3. **O protagonista é a exceção**: "Todo mundo ganhou, menos eu." / "Mas o Ryan tinha um problema."
4. **Esforço ou mistério** em frases curtas, com repetição (bordão "Hush, hush, hush!", contagem de metros).
5. **Virada** perto dos 55 a 65 s: o número chega a zero e vira terror; a deusa tem 0 seguidores; ele é contratado.
6. **Gancho final**: pergunta para os comentários ("Eu aceito ou não? Comenta que eu conto na parte 2"), um susto, ou um bordão que fecha o loop.

Regras de texto:
- Frases de **3 a 10 palavras**. Uma ação por frase.
- **Números grandes na tela** como elemento visual da regra (12 km, 5 m, nível S, 0 seguidores).
- Narrador em **1ª pessoa** (deusa, hambúrguer) ou 3ª pessoa (alma gêmea). As falas de outros personagens são ditas pelo próprio narrador, mudando o tom.

## 3. Voz

| Medida | Alma gêmea (PT) | Hambúrguer (EN) | Deusa (PT) |
|---|---|---|---|
| Palavras por minuto | ~170 no início, ~85 no clímax | 228 | **266** |
| Pausas > 0,35 s | muitas (0,5 a 1,2 s) | poucas | **só 1** |

- Voz masculina jovem (16 a 30 anos), clara, média-alta, voz de IA bem limpa.
- **Padrão para o canal (tipo "deusa"):** quase sem respiro, 230 a 270 ppm. Para história de **suspense** (tipo "alma gêmea"): começa rápida e vai desacelerando até pausas de 1 s antes da revelação.
- Ênfase forte na palavra-chave de cada frase (que também aparece destacada na legenda).
- Reações vocais: suspiro de derrota ("Ahhh... almost"), bordões gritados, sussurro processado no susto.
- **Conferência:** todo áudio do Gemini passa pelo Whisper (ver `CLAUDE.md`).

## 4. Edição: cortes e câmera

| Medida | Alma gêmea | Hambúrguer | Deusa |
|---|---|---|---|
| Planos | 33 | 62 | 54 |
| Duração mediana | 1,2 s | 1,3 s | **1,15 s** |
| Plano mais longo | 15,7 s (final de terror) | 4,6 s | 3,1 s |

- **Um corte a cada 1 a 1,5 s**, quase sempre colado ao começo de uma frase ou palavra-chave.
- **Transições:** 90% corte seco. Os outros 10% são **chicote de câmera com borrão de movimento** (whip pan ou tilt para o céu, de 0,1 a 0,2 s) para mudar de lugar.
- **Câmera viva em todo plano:** push-in lento, travelling acompanhando o personagem, leve órbita. Nunca fica totalmente parada.
- **Variação de enquadramento:** plano geral do mundo → plano médio do personagem → close de reação (olhos arregalados, boca aberta) → close de objeto/mão (POV embrulhando, espada no vidro).
- **Close de reação a cada 3 ou 4 planos.** É o principal "efeito" emocional.
- Efeitos na imagem: partículas (fogo, água, faíscas, confete), vidro rachando, coluna de luz, telas de status em UI flutuante, números em 3D sobre a cabeça.

## 5. Visual

**Decisão do dono (15/12):** estilo **B, bonecos de blocos bem estilizados, no visual de jogo tipo Roblox** (cabeça cilíndrica/quadrada lisa, corpo de blocos, rosto simples de decalque, cores chapadas vivas, render de jogo). **Nenhum plano pode ser imagem parada com zoom:** todo plano é vídeo com movimento real (personagem e câmera). A imagem do Gemini serve só como quadro inicial para o gerador de vídeo.

### Variantes vistas nas referências

| Variante | Exemplo | Descrição |
|---|---|---|
| A. Cartoon 2D em cenário 3D | Alma gêmea | Personagens chapados, cabeça redonda e grande, contorno fino, olhos grandes de óculos; cenários 3D estilizados, cores saturadas, iluminação de cinema (azul à noite, âmbar no interior) |
| B. Bonecos de blocos | Hambúrguer | Bonecos de brinquedo com corpo em blocos, cores vivas, render 3D macio, cenário de cidade festiva |
| C. Mundo de voxels | Deusa | Mundo de cubos com iluminação realista (shaders), personagens de cubos; deusas em estilo anime |

> Para o canal: usar **personagens e mundos próprios** inspirados no gênero (bonecos de blocos / voxels / cartoon), **sem** marcas, logos ou personagens de jogos existentes (Roblox, Minecraft, etc.).

## 6. Legendas

- **Uma palavra por vez**, centralizada, a cerca de 70% da altura (ou na metade, no estilo "alma gêmea").
- Fonte sans **bold arredondada** (tipo Poppins/Montserrat ExtraBold), branca com contorno ou sombra preta.
- **Palavra-chave em vermelho** (ex.: "10 anos", "nível S", "de nível"). No hambúrguer, todas amarelas.
- Na alma gêmea: letras maiúsculas pequenas, brancas.
- Card de fechamento: balão de comentário + "ACEITO" (verde) "OU NÃO?" (vermelho).

## 7. Música

- **Cama musical contínua**, sem silêncio. Fica 8 a 18 dB abaixo da voz, com ducking.
- Gênero conforme o clima: trap cômico de treino a 135 a 140 BPM (hambúrguer); orquestral/trap de aventura RPG a 120 a 125 BPM (deusa); orquestral de mistério → drone → horror industrial (alma gêmea).
- **Um "drop"** (a música corta de 1 a 3 s) no momento de derrota ou antes do susto, e depois volta.

## 8. Efeitos sonoros (1 a cada 3 a 5 s)

- **Whoosh** em toda transição com chicote e em todo movimento rápido.
- **Ding/chime** quando um número chega ao alvo ou quando uma tela de status abre.
- **Impactos/batidas de coração** em cada passo de contagem regressiva.
- Foley da ação: fogo, água, slime, vidro batendo → quebrando, papel, chapa.
- Comédia: record scratch, buzzer, "pop".
- Susto: corte do áudio → sussurro processado → stinger metálico.

## 9. Processo de produção (do tutorial)

1. Pedir ao ChatGPT (ou Claude) um **roteiro cena a cena** de uma história "in this world/nesse mundo" **e uma única imagem de referência** com os modelos dos personagens e os cenários (folha de personagens).
2. No OpenArt: Quick Start → **Short Film**. Colar o roteiro, escolher o estilo visual (Cinematic ou personalizado), definir a duração (~45 s) e **adicionar a folha de referência**. Depois clicar em "Direct my short film".
3. Nossa versão: roteiro escrito aqui → voz Gemini (conferida no Whisper) → folha de personagens no OpenArt → clipes de vídeo por cena no OpenArt → montagem com ffmpeg, legendas palavra por palavra, música do ElevenLabs e efeitos sonoros.


---

# 10. ESTILO ESCOLHIDO: bonecos de blocos estilizados (ref4 e ref5)

Analisados quadro a quadro: tiras de 7 quadros (30 fps) em cada um dos 143 cortes (`referencias/ref4|ref5/transicoes_*.jpg`), análise plano a plano do Gemini (`video_gemini.md`) e áudio (`ref4/audio_gemini.md`). O ref5 veio **sem áudio**.

## Números

| Medida | ref4 (92 s) | ref5 (169 s) |
|---|---|---|
| Cortes | 69 | 74 |
| Plano mediano | ~1,2 s | ~2,0 s |
| Voz | 164 ppm, 36 pausas > 0,35 s (máx. 1,2 s) | sem áudio |

## Visual

- Bonecos de blocos com **plástico fosco e liso**, sem textura de pele. Cabeça quadrada de cantos arredondados, braços e pernas retangulares, mãos em bloco.
- **Rosto de decalque 2D chapado** sobre o bloco: olhos simples (pontos, traços ou olhos grandes de anime), sobrancelhas grossas e boca de traço. Detalhes de mangá: gota de suor, lágrima em sprite, sombra embaixo dos olhos, cicatriz.
- **A expressão muda por troca instantânea do decalque** (boca reta → sorriso, olhos meio fechados → arregalados). Não há deformação suave.
- Cenários **low-poly** (montanhas pontudas, pinheiros de cone, telhados orientais), com névoa volumétrica.
- **Iluminação dramática por ato:**
  - prólogo: vermelho/laranja, com lua gigante;
  - dia: tons pastel e neutros;
  - noite/magia: azul-marinho e ciano, com raios de luz e bloom amarelo;
  - flashback: sépia ou P&B com vinheta.
- Pontos de cor emissivos: olhos neon, cristal vermelho "ERROR", letras de rank brilhando (A, C, SSS).
- UI dentro do cenário: placas "RANK ?", letras de rank em totens e telas de status.

## Câmera e movimento

- **Push-in frontal em mais de 50% dos planos**: lento no suspense, rápido no impacto.
- Contra-plongée com tilt-up para mostrar o tamanho de monstros e guerreiros (cerca de 25%).
- Câmera tremendo (shake) em todo impacto: golpe, magia, corrente quebrando (~15%).
- Travelling e pan lateral para apresentar grupos e lugares.
- **Nunca parada.** Mesmo os closes têm um push-in sutil e contínuo.
- O personagem sempre faz algo: anda, vira a cabeça, levanta o braço, cai, treme. Ninguém fica imóvel.
- Alternância rígida: **ação/desafio → reação** (close no rosto do protagonista ou da plateia).

## Transições (medidas quadro a quadro)

- **~96% corte seco**, de um quadro para o outro, sem quadro intermediário.
- Flash de luz/clarão (2 a 3 quadros de bloom branco ou dourado) só nos momentos mágicos: renascer, voltar no tempo.
- Fade do preto/branco só na abertura e no fim de um "capítulo".
- Snap zoom (corte na ação com zoom rápido) para impacto, uso raro.
- Corte sempre na **batida da fala**: o novo plano entra junto com a palavra que ele mostra.

## Legenda

- Uma palavra por vez, no centro da tela (~45 a 50% da altura no ref5, ~70% no ref4).
- Fonte sans **ExtraBold arredondada** (Poppins/Montserrat Black), branca com sombra/contorno escuro suave.
- **Pop de entrada:** escala de ~60% → 100% em 3 quadros (0,1 s).
- Palavras-chave em **amarelo/dourado** (heroes, time, genius, Rank).

## Voz (ref4)

- Masculina, 18 a 25 anos, **médio-grave, firme, calma e fria** (anti-herói confiante). Voz de IA limpa, sem respiração.
- 1ª pessoa, cerca de **165 ppm**, frases curtas e secas ("Rank C. The whole clan went silent.").
- **Micro-pausa de 0,5 a 1,2 s antes e depois de cada revelação** (Rank C, "trash", "nobody was laughing").
- Falas de outros personagens: mesmo narrador, com tom mais sarcástico ou mais grave e ameaçador.
- Fim: cliffhanger dito em tom baixo e misterioso, com corte seco.

## Música (ref4)

- Orquestral épico + trap sombrio, ~120 BPM: cordas em ostinato, 808, piano escuro, taikos.
- Estrutura: intro sombria com riser (0 a 13 s) → batida entra no "renascimento" → **cai/esvazia na revelação ruim** (Rank C) → volta mais rápida → clímax pesado na luta → termina num drone grave.
- Fica 8 a 12 dB abaixo da voz, com ducking.

## Efeitos sonoros (ref4)

- Whoosh e zumbido mágico (magia), whoosh reverso (voltar no tempo), slam sub-grave no salto de cena, chime dourado (rank alto), som seco de "bloqueio" (rank baixo), passos em pedra, baques de golpe estilo anime, risadas de deboche ao fundo e sub-drop no gancho final.

## Ganchos de roteiro do gênero

- "In this world / Nesse mundo" + regra de ranking/poder ("Walk into the light until it stops you").
- O protagonista é subestimado (Rank C, "ERROR", sem bênção), mas tem um segredo (renasceu, tem um monstro sombra).
- Humilhação → virada → um observador poderoso vê tudo (cliffhanger para a parte 2).

## Produção: o que muda

1. Folha de personagens **no estilo acima** (blocos foscos, rosto de decalque, low-poly, luz dramática). Nada de "Pixar".
2. Cada plano é um **clipe de vídeo** de 3 a 5 s (OpenArt image2video), com movimento descrito no prompt: push-in, ação do personagem, troca de expressão e shake no impacto.
3. Na montagem: corte seco na palavra, clarão só no momento mágico, legenda com pop e palavra-chave amarela.
4. Voz Gemini fria e confiante (~165 ppm), conferida no Whisper, com pausas antes das revelações.

## 11. Ref6 (hambúrguer, versão completa de 91 s): ritmo medido

- **62 planos em 91 s.** Mediana de 1,32 s e média de 1,47 s. 26 planos têm menos de 1 s, 22 ficam entre 1 e 2 s, 11 entre 2 e 3 s e só 3 passam de 3 s.
- **Fala: 228 palavras por minuto** (em inglês), com pausas curtas de 0,35 a 0,9 s, só em viradas da história. O nosso Short 01 ficou em **127 ppm**: lento demais. Meta para o português: **180 a 200 ppm**.
- **Câmera quase parada dentro do plano** (deriva e push-in leves). O dinamismo vem do **corte**: troca de enquadramento a cada frase e às vezes a cada palavra.
- **Variedade de planos:** aberto de cidade → médio do personagem → **POV ou insert de mãos e objetos** (embrulhar, relógio, carta) → close de reação → **contraplano** do outro personagem. Não aparecem dois planos iguais seguidos.
- **Refrão** ("Hush, hush, hush!") com 4 a 6 cortes de 0,2 a 0,5 s no ritmo, todos em inserts. É a "assinatura" que volta a cada 10 a 15 s.
- A legenda troca a cada palavra, acompanhando a fala rápida.

### Como adaptar
1. Cada clipe de 10 s do Muse vira **3 ou 4 planos** de 0,8 a 1,8 s: momentos diferentes do clipe e **punch-in** (corte com zoom de 1,3x a 1,6x) para criar close e plano médio a partir do mesmo clipe.
2. Gerar no Muse **clipes curtos de 5 s de inserts**: mãos, objetos, POV, reações, contraplanos.
3. Narração a 180–200 ppm: voz acelerada de 1,1x a 1,2x, sem pausas longas, a não ser antes do gancho.
4. Um "refrão" visual e sonoro próprio para cada história. No Leo: o "0" acendendo com um *bzzt* e 3 cortes rápidos.

## 12. Ref7 e Ref8 (saga "Valdrak", 1ª pessoa): falas de personagens e transições

Medidas: ref7 com 168,5 s, 30 cortes e 161 ppm; ref8 com 162 s, 26 cortes e 158 ppm. Os planos duram de 5 a 6 s, mas há movimento dentro deles (HUD, números de dano, personagem se mexendo).

**Troca de voz quando um personagem fala** (medida pelo tom médio):
- Narrador, cerca de 110 Hz.
- Varek ("Nada pessoal, Dorben..."): outra voz, mais aguda (cerca de 144 Hz). A imagem corta para ele em plano médio, com uma etiqueta de nome em cima.
- Rei Caído ("Eu também já fui jogador, garoto..."): voz grave com eco. A imagem são olhos roxos no escuro e um flashback em círculo ("HÁ MUITOS ANOS").
- Sistema ("Vida, zero. Conversão em monstro, iniciada"): voz processada, robótica, com janela de HUD na tela.
- Sempre o narrador anuncia ("aí a voz do Rei falou...") e o personagem fala em seguida, sem sincronia labial.

**Transições observadas, quadro a quadro:**
1. Corte seco é a regra (a maioria).
2. Clarão branco de 2 ou 3 quadros em impacto e revelação (golpe, "conversão cancelada", acordar no campo).
3. Tela vermelha ou tremida no golpe (dano em números vermelhos).
4. Fade pelo preto na troca de mundo ou de tempo (morte, depois o campo).
5. Janela de HUD que abre com zoom sobre o plano, em vez de cortar.
6. Silhueta sobre cor chapada (vermelho ou roxo) em momentos de traição ou flashback.

**O que a montagem passou a usar** (`montar_v2.py`): `fala` (tremidinha), `tag` (nome de quem fala no terço de baixo), `entra: zoom` (zoom-through de 5 quadros com desfoque), `tremor` (impacto), `clarao` e `preto` (troca de cenário). Vozes: guardiã com Gacrux (-1 semitom e eco), Téo com Puck (+3 semitons). As duas foram conferidas no Whisper; a Fenrir engoliu o "Ei" e foi descartada.
