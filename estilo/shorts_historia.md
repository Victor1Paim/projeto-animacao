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
