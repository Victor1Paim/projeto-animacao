# Bíblia de produção: "O garoto do número zero" (Short 01)

Formato: 9:16 vertical, cerca de 55 s, 8 cenas. Cada cena é gerada no **Muse (Meta)** com até 10 s; aqui só usamos os melhores 3 a 7 s de cada uma.
Voz: Gemini (Kore), conferida no Whisper. Áudio: **só efeitos** (ElevenLabs), sem música.

---

## 0. Como usar esta bíblia

1. Gere primeiro as **imagens de referência** (seção 2) e use as mesmas em todas as cenas, para o Leo não mudar de cara.
2. Para cada cena, gere a **imagem inicial** (prompt IMG) e depois o **vídeo** a partir dela (prompt VID), com 10 s.
3. Todo prompt começa com o **BLOCO DE ESTILO** colado inteiro. Não resuma.
4. Gere **2 versões** de cada cena. Eu escolho a melhor e corto.
5. Ponha os arquivos na pasta do Drive com estes nomes:
   `cena01_v1.mp4`, `cena01_v2.mp4`, `cena01_img.png`... Eu baixo, confiro cada cena e cada transição, corto e monto.
6. Peça sempre: **sem legenda, sem texto na tela, sem música, sem marca d'água**. O som do Muse é descartado.

---

## 1. Bloco de estilo (colar no início de TODO prompt)

```
STYLE: stylized 3D blocky game-avatar world (Roblox-like but original), smooth matte plastic characters made of simple blocks, flat 2D decal faces (simple black eyes and mouth), low-poly town with chunky shapes, cinematic lighting: warm orange key light, strong blue rim light, soft volumetric fog, shallow depth of field, rich saturated dusk colors, high contrast, film-like. Vertical 9:16, 1080x1920. No text, no subtitles, no watermark, no UI.
```

Regras de câmera (colar no fim de todo prompt de vídeo):
```
CAMERA RULES: camera is ALWAYS moving (slow push-in, orbit or tilt), never static. Motion with strong ease-in-out. No cuts inside the clip, one continuous shot.
```

---

## 2. Personagens e elementos fixos

| Nome | Prompt (colar quando aparecer) |
|---|---|
| **LEO** | `LEO: 12-year-old blocky boy avatar, square head, spiky black hair block, dark navy jacket with a single vertical red stripe, black pants, beige block hands. Above his head floats a glowing cyan hologram number "0".` |
| **TÉO (rival)** | `TEO: tall blocky boy avatar, blond hair block, bright yellow hoodie, smug face decal. Above his head floats a glowing golden hologram number "97".` |
| **MULTIDÃO** | `CROWD: various blocky avatars in colorful clothes, each with a different glowing hologram number floating above the head (12, 45, 63, 88, 31).` |
| **GUARDIÃ** | `KEEPER: old blocky woman avatar, long grey hair block, dark purple hooded robe, glowing white eyes decal, holding a lantern.` |
| **A PORTA** | `THE DOOR: ancient crooked wooden door with iron rivets, standing alone in a dark alley, cyan light leaking through the cracks.` |

**Imagens de referência** (gerar primeiro, como imagem):
- `ref_leo.png`: `[ESTILO] Character turnaround sheet of LEO: front, side, back views, neutral pose, plain grey background. [LEO]`
- `ref_teo.png`: o mesmo com [TEO].
- `ref_cidade.png`: `[ESTILO] Wide establishing view of a low-poly block town at dusk: cobblestone street, chunky houses with warm glowing windows, hanging lanterns, pointy mountains and cone pine trees behind, orange sky.`

> Se o Muse desenhar os números errados (ex.: "07" em vez de "0"), tudo bem: **eu ponho os números na montagem**. Nesse caso troque "glowing hologram number" por "a soft glowing spot of light floating above the head".

---

## 3. Roteiro e cenas

Os tempos são da narração. "Usar" indica o trecho do clipe de 10 s que vou aproveitar.

### CENA 01: O mundo (0,0 a 6,0 s)
**Narração:** "Nesse mundo, todo mundo nasce com um número de sorte em cima da cabeça."
**IMG:** `[ESTILO] [CROWD] Low wide shot of the busy block-town street at dusk, many avatars walking, each with a glowing number above the head, lanterns, fog, mountains behind.`
**VID:** `[ESTILO] [CROWD] Camera starts high above the rooftops and swoops down in one smooth crane move to street level among the walking crowd, numbers glowing and bobbing above their heads, lanterns swinging slightly. Ends at eye level. [CAMERA RULES]`
**Usar:** 1 a 7 s · **Efeitos:** vento, multidão abafada, *whoosh* na descida
**Saída:** corte seco com chicote para a esquerda

### CENA 02: Sorte grande (6,0 a 10,5 s)
**Narração:** "Quanto maior o número, mais sorte você tem."
**IMG:** `[ESTILO] [TEO] Medium shot of TEO walking confidently on the street, golden 97 glowing above his head.`
**VID:** `[ESTILO] [TEO] TEO walks toward camera, a gold coin falls from the sky right into his hand, he catches it without looking and smirks; camera fast whip-pan in from the left then slow push-in to his face. [CAMERA RULES]`
**Usar:** 0 a 5 s · **Efeitos:** *whoosh*, "plim" de moeda, brilho

### CENA 03: O zero (10,5 a 15,0 s) — gancho
**Narração:** "Mas o Leo... nasceu com zero."
**IMG:** `[ESTILO] [LEO] Low-angle hero shot of LEO standing alone in the middle of the street, crowd blurred behind, cyan "0" above his head, dramatic backlight.`
**VID:** `[ESTILO] [LEO] Dramatic slow push-in from low angle toward LEO's face; the cyan 0 above his head flickers on with a small flash; LEO looks up at it, face changes from neutral to sad. Fog drifting. [CAMERA RULES]`
**Usar:** 2 a 7 s · **Efeitos:** grave de impacto (boom) no "zero", zumbido de holograma
**Entrada:** clarão branco de 2 quadros

### CENA 04: Azar (15,0 a 22,0 s)
**Narração:** "Tudo dava errado pra ele. Tudo."
**IMG:** `[ESTILO] [LEO] LEO holding a big ice cream cone on a sunny block-town sidewalk.`
**VID:** `[ESTILO] [LEO] Comedic chain: LEO trips on a loose cobblestone, the ice cream flies up in slow motion and lands on his head; a block pigeon lands on top of it. Camera follows the ice cream up and back down with a quick tilt. Exaggerated cartoon timing. [CAMERA RULES]`
**Usar:** 1 a 8 s · **Efeitos:** tropeço, *whoosh* lento, "splat", arrulho de pombo

### CENA 05: Risadas (22,0 a 28,0 s)
**Narração:** "E todo mundo fazia questão de lembrar."
**IMG:** `[ESTILO] [TEO] [CROWD] Group of kids led by TEO pointing and laughing at the camera, low angle, numbers glowing above them.`
**VID:** `[ESTILO] [TEO] [CROWD] POV of LEO: the group laughs and points down at the camera, camera slowly pushes back (dolly out) and tilts down as if LEO is shrinking, warm light turns colder. [CAMERA RULES]`
**Usar:** 1 a 7 s · **Efeitos:** risadas abafadas e distorcidas, grave de tensão

### CENA 06: A porta (28,0 a 36,0 s)
**Narração:** "Até que uma noite... ele encontrou uma porta que não estava ali antes."
**IMG:** `[ESTILO] [LEO] [THE DOOR] Night, narrow dark alley, LEO from behind looking at THE DOOR, cyan light leaking through the cracks, his 0 glowing faintly.`
**VID:** `[ESTILO] [LEO] [THE DOOR] Slow tracking shot over LEO's shoulder toward THE DOOR; the door slowly creaks open by itself, bright cyan light spills out and wind blows dust and leaves toward the camera; LEO's hair flutters. [CAMERA RULES]`
**Usar:** 0 a 8 s · **Efeitos:** **porta rangendo**, vento forte, zumbido mágico subindo
**Saída:** zoom para dentro da luz (transição "zoom-through")

### CENA 07: A guardiã (36,0 a 46,0 s)
**Narração:** "Lá dentro, uma voz disse: zero não é falta de sorte... é sorte que ainda não foi usada."
**IMG:** `[ESTILO] [KEEPER] [LEO] Inside a huge dark room full of floating glowing numbers like stars, KEEPER standing with a lantern facing LEO.`
**VID:** `[ESTILO] [KEEPER] [LEO] Camera orbits slowly around LEO and the KEEPER; thousands of tiny glowing numbers float in the air like fireflies; the KEEPER raises her lantern and LEO's 0 starts pulsing brighter in sync. [CAMERA RULES]`
**Usar:** 0 a 10 s (dividir em 2 planos com corte seco no meio) · **Efeitos:** ambiente mágico grave, sino distante

### CENA 08: Explosão (46,0 a 55,0 s): clímax e gancho
**Narração:** "E naquele momento, o zero dele... começou a pegar fogo."
**IMG:** `[ESTILO] [LEO] Close-up of LEO looking up, his 0 hologram cracking with fiery orange light.`
**VID:** `[ESTILO] [LEO] The cyan 0 above LEO's head cracks, ignites into a spinning ring of fire, then bursts into a huge fireball explosion of light that fills the frame; LEO's face lit orange, eyes wide. Camera shakes and pushes in hard. [CAMERA RULES]`
**Usar:** 1 a 9 s, corte seco no pico do clarão (final em aberto, gancho para a Parte 2)
**Efeitos:** estalo de rachadura, **bola de fogo**, **explosão** grande, zumbido no ouvido no fim

---

## 4. Lista de efeitos sonoros (ElevenLabs)

vento de rua, multidão abafada, *whoosh* ×6, moeda/plim, brilho mágico, boom grave, zumbido de holograma, tropeço, splat, pombo, risadas distorcidas, grave de tensão, **porta rangendo**, vento forte, sino distante, rachadura, **bola de fogo**, **explosão**, zumbido no ouvido.

## 5. Checklist de conferência (feito por mim em cada cena)

- Leo com a mesma cara, roupa e listra vermelha?
- Câmera em movimento o tempo todo, sem quadro congelado?
- Algum texto, legenda ou marca d'água? (descartar)
- Mãos ou rostos derretendo? Membros a mais?
- Movimento compatível com o corte seguinte (direção do chicote, do zoom)?
- Melhor trecho de 3 a 7 s marcado com o tempo de entrada e de saída.

---

## 6. Regra de fala dos personagens (tirada quadro a quadro do ref4 e do hamburguer)

- O **narrador** é o próprio personagem principal (o Leo, em 1ª pessoa ou contando). De vez em quando, entra a fala de outro personagem.
- **Não há sincronia labial.** Quem fala ganha um plano **médio ou close, de frente**, com a **boca do decalque aberta e parada** (um "o" pequeno ou boca de fala) durante toda a frase.
- O "movimento de fala" vem de **micro-tremidas e balanço** do corpo e da cabeça (de 2 a 4 px, de 6 a 10 vezes por segundo) mais um push-in lento. No ref4, o herói fala "Any last words?" com a boca aberta, o corpo quase parado e só a câmera e o tremor vivos.
- Depois da fala, **corte seco para o close de reação** de quem ouve: rosto parado, expressão trocada (sorriso de canto, susto).
- No ref4 e no hamburguer, a fala ocupa um plano de 1 a 2 s. A legenda continua palavra por palavra.

**Trecho para colar no prompt VID quando o personagem fala:**
```
TALKING: the character faces the camera in a medium close-up, mouth decal OPEN as if speaking (held open, no lip-sync), tiny rhythmic head bobs and body jitters as if talking energetically, slow push-in. Background characters stay still.
```
O tremor extra eu acrescento na montagem, se precisar.

## 7. Conferência: Cena 01 (Muse)
- **v1: aprovada.** Descida de câmera dos telhados até a rua, números legíveis (12, 45, 22, 63, 77), multidão andando e, no fim, um garoto de jaqueta azul de cara triste, que funciona como prévia do Leo. Usar de 0 a 6 s, ou de 0 a 4 s mais de 8 a 10 s no close.
- v2: boa, mas os números se repetem e se sobrepõem ("27 77"). Fica como reserva.

## 8. Conferência das cenas 01 a 08 (Muse, 1ª rodada)

| Cena | Escolha | Situação | Problema |
|---|---|---|---|
| 01 | v1 | **REFAZER** | Cabeças sem número na multidão e no close final (garoto de azul e menina de amarelo). |
| 02 | v2 | **REFAZER** | O "97" do Téo **some** depois de 2 s nas duas versões. A moeda cai do céu só na v2. |
| 03 | v1 (0 a 5 s) | Aprovada, com ressalva | O "0" fica sempre presente. A multidão desfocada ao fundo está sem números. |
| 04 | — | **REFAZER** | O "0" do Leo **some** depois de 1 a 2 s nas duas versões. A ação (tropeço, sorvete na cabeça, pombo) está ótima. |
| 05 | v2 (0 a 4 s) | Aprovada | Números da multidão presentes. Depois de 4 s, o "97" fica cortado no alto e ilegível. |
| 06 | v1 | Aprovada | O "0" fica visível o tempo todo e a porta se abre com luz. |
| 07 | v1 | Aprovada, com ressalva | A guardiã fala de boca aberta e os números flutuam. Decidir: a guardiã fica **sem número**? Pode ser de propósito, como um mistério. |
| 08 | v1 | Aprovada | O 0 vira um anel de fogo e depois a explosão. A v2 tem um defeito no rosto. |

## 9. Lições do pacote mestre v2 (Muse)
- **Nunca pôr nomes entre aspas no prompt** ("PICO", "FREIO", nomes de personagem como rótulo). O Muse desenhou essas palavras em placas e mochilas. Descrever a curva só pelo comportamento ("slow start, fast middle, soft settle"), sem o nome.
- O Muse diz que conferiu a regra dos números, mas falha. Exemplos: o "LEO 0" escrito no S28 v2 e o Leo sem o 0 no S19. **Sempre conferir por conta própria.**
- Correções feitas na montagem: punch-in de 1,8x no S28 para tirar o texto e o 0 colocado por cima da cabeça do Leo no S19, acompanhando o movimento.
- Planos com cabeças sem número só entram no trecho limpo. Exemplos: o S02 só de 3 a 4,6 s, depois que os números aparecem; o S12 só no close.

## 10. Pausa (16/12/2026): próximo passo
- O dono pediu: a guardiã com voz claramente FEMININA (a Gacrux com -1 semitom e eco soou masculina) e o Téo com outra voz.
- Opções já pensadas: guardiã com Vindemiatrix, Achernar ou Leda, sem baixar o tom e com eco leve; Téo com Zephyr, Laomedeia ou Achird a +2 semitons (voz de criança). Conferir no Whisper, juntar em voz/b05 e b07 (originais em voz/orig) e rodar montar_v2.py.
