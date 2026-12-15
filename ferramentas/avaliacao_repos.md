# Avaliação dos repositórios sugeridos (15/12/2026)

Critério: serve para o nosso fluxo? (Shorts verticais de bonecos de blocos, Blender sem GPU na nuvem, OpenArt para cenas difíceis, montagem com ffmpeg/HyperFrames.)

Nenhum desses repositórios traz uma skill pronta. Todos são **programas**, e a maioria tem interface gráfica, o que não roda nesta máquina sem tela.

| Repositório | O que é | Usamos? | Por quê / o que fizemos |
|---|---|---|---|
| **FreeMoCap** | Captura de movimento sem marcadores a partir de vídeo de câmera comum; exporta para o Blender | **Sim, virou skill** | Dá gestos e atuação naturais aos bonecos (reações, apontar, cair, tremer) sem animar à mão. Skill `mocap-boneco`: vídeo de celular → poses (MediaPipe, o mesmo motor do FreeMoCap) → rotações do `blender/boneco.py`. |
| **Effekseer** | Editor de partículas para jogos (runtime próprio, DirectX/Vulkan) | Só a ideia | O runtime não roda no Blender nem sem GPU. As partículas (clarão, faíscas, poeira, cacos) serão presets no próprio Blender. |
| **OpenVDB** | Biblioteca de volumes (fumaça, névoa, nuvens) | Já incluso | O Blender já traz o OpenVDB embutido. A névoa e a fumaça usam isso por dentro, sem instalar nada. |
| **Natron** | Compositor estilo After Effects/Nuke | Não | GUI pesada. O que precisamos de composição (brilho, cor, clarão, legenda) já é feito pelo compositor do Blender, pelo ffmpeg e pelo HyperFrames. |
| **Theatre.js** | Animação para web (Three.js/HTML) com editor visual de keyframes | Não | Sobrepõe o HyperFrames + GSAP, que já temos em skills. As curvas da casa estão em `ferramentas/editor_de_curvas.html` + `blender/curvas.py`. |
| **OpenToonz** | Animação 2D tradicional (usado pelo Studio Ghibli) | Não | 2D desenhado à mão, com interface gráfica. Nosso estilo é 3D de blocos. |
| **Pencil2D** | Animação 2D desenhada quadro a quadro | Não | Mesmo motivo do OpenToonz. |
| **Synfig** | Animação 2D vetorial com interpolação | Não | 2D. Tem renderizador por linha de comando, mas o HyperFrames já cobre os gráficos 2D (UI de status, números, cards). |

## Quando reconsiderar

- **OpenToonz/Synfig/Pencil2D:** só se o canal abrir uma série em 2D desenhado (como a variante "alma gêmea").
- **Natron:** só se precisarmos de composição complexa que o Blender/ffmpeg não resolvam.
