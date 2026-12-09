# SKILL-HERMES-3D-005 — Three.js Atualizado (r186)

**Status:** DOCUMENTED (criada em 2026-12-08, destilada das skills de score 0 de CloudAI-X/threejs-skills — MIT; homologação = primeiro uso real numa cena do Felipe com a tabela aplicada)
**Versão:** 1.0
**Fonte:** CloudAI-X/threejs-skills (GitHub, 5.012 stars, MIT) — sub-skills usadas: fundamentals, animation, geometry, lighting, loaders, materials, performance, postprocessing, shaders, textures (todas score 0 no SkillSpector, relatório `tools/skillspector-reports/threejs-skills.json`). NÃO usadas: asset-pipeline (12), interaction (20), react-three-fiber (20) — CAUTION no scan, retidas no portão.

## Ideia central

O three.js muda rápido (r160→r186 trocou loaders, relógio, pós-processamento e o sistema de cor) e o código gerado de memória mistura releases — o resultado é cena que não resolve o import, textura lavada, luz que não acende ou warning de depreciação. Esta skill fixa a versão de referência (**three r186**, `three@0.186`) e carrega a tabela de correções vigentes: antes de escrever ou depurar uma cena, conferir o padrão contra a tabela. Erro de API em cena three.js se suspeita PRIMEIRO de padrão de release antiga, não da lógica da cena.

## Quando usar

- Criar ou editar qualquer cena three.js (Spaces do Olympus Residence, orbe do Zeus, tours 3D, heros com WebGL).
- Depurar erro de import, textura sem cor, luz fraca demais, sombra que some, pós que não aplica.
- Revisar código three.js gerado por outro agente/modelo antes de integrar.

## Entradas

- A cena ou o código three.js a escrever/corrigir.
- A versão alvo (padrão desta skill: r186; se o projeto fixa outra, declarar e ajustar a tabela mentalmente — as correções valem do r186 olhando pra trás).

## Saídas

- Código three.js que resolve no import map padrão (`three` + `three/addons/`), sem APIs removidas/deprecadas, com cor e luz em unidades físicas.

## Método — as correções vigentes (r186)

### Carregamento e imports
- `build/three.js` / `build/three.min.js` **não existem desde o r161**: three.js no browser é ES module atrás de import map (`import * as THREE from "three"`).
- O specifier `three/examples/jsm/...` **não resolve** no import map padrão → usar sempre `three/addons/...` (loaders, postprocessing, utils, lines).
- Node materials vivem em `three/webgpu` e funções TSL em `three/tsl` — o módulo `three/nodes` **não existe**.

### Relógio e loop
- `THREE.Clock` **deprecado no r183** → `const timer = new THREE.Timer(); timer.connect(document);` e a cada frame `timer.update()` antes de `timer.getDelta()` / `timer.getElapsed()`. (`getElapsedTime()` chamava `getDelta()` por dentro e zerava o delta seguinte — o mixer travava.)
- `requestAnimationFrame(animate)` manual → `renderer.setAnimationLoop(animate)` (recomendado pelos dois renderers; é o caminho que entrega frames ao WebXR e que espera o init assíncrono do WebGPURenderer).

### Cor, textura e ambiente
- `renderer.outputEncoding` / `texture.encoding = THREE.sRGBEncoding` **não existem mais** → `texture.colorSpace = THREE.SRGBColorSpace` em mapas de COR; mapas escalares (normal, roughness, metalness, ao, alpha) ficam em `NoColorSpace`. Mapa de cor sem colorSpace renderiza lavado.
- `scene.background = textura` / `scene.environment = texturaHDR` exigem `textura.mapping = THREE.EquirectangularReflectionMapping` antes — sem isso, desenha um quad plano em tela cheia. O renderer já faz o PMREM do equirect sozinho: PMREM manual só adiciona código.
- Intensidade do ambiente da cena: `scene.environmentIntensity` (o `material.envMapIntensity` só escala o envMap próprio do material, que é null quando a luz vem de `scene.environment`).

### Luz e sombra (unidades físicas sempre)
- `physicallyCorrectLights` / `useLegacyLights` **não existem mais**: luz física é o único modo. Point/Spot têm intensidade em **candela** com queda inversa ao quadrado — intensidade 1 quase não ilumina à distância; valores típicos vão às dezenas/centenas, com `distance` coerente.
- `renderer.shadowMap.type = THREE.PCFSoftShadowMap` **deprecado no r182** → `THREE.PCFShadowMap` (já é suave; o renderer avisa e cai pra ele).
- Luz NÃO é filtrada por layers por mesh: `light.layers.set(1)` testa contra a câmera e apaga a luz da cena inteira. Seleção de luz por material é via node material.
- O `far` da câmera de sombra de Point/Spot é sobrescrito pelo `distance` da luz a cada passe — controlar o alcance pelo `distance` (far manual só vale com distance = 0). O fov da sombra do Spot é recalculado de `angle × focus` — controlar por `spotLight.shadow.focus`.
- `LightProbeGenerator.fromCubeRenderTarget` é **async** — `await` antes de `copy()`.

### Loaders
- `RGBELoader` → **`HDRLoader`** (renomeado no r180; importar de `three/addons/loaders/HDRLoader.js`).
- Todo loader tem `loadAsync(url)` — nada de embrulhar `load()` em Promise manual.
- `KTX2Loader.detectSupportAsync` deprecado no r181 → `await renderer.init(); ktx2Loader.detectSupport(renderer)`. Draco/KTX2 carregam do próprio pacote three por padrão; path pinado de outra release quebra o loader.
- `renderer.capabilities.getMaxAnisotropy()` só existe no WebGLRenderer → `renderer.getMaxAnisotropy()`.
- Clonar modelo com esqueleto: `SkeletonUtils.clone(gltf.scene)` — `Object3D.clone()` compartilha o esqueleto e as cópias seguem os ossos do original.
- PLYLoader mantém propriedades double como atributos Float64, que o WebGLRenderer não sobe (throw) — converter pra Float32BufferAttribute.

### Pós-processamento
- Toda cadeia do EffectComposer termina em **`OutputPass`** (aplica tone mapping, exposição e espaço de cor de saída). `GammaCorrectionShader` sozinho NÃO substitui. FXAA precisa de entrada sRGB → vem DEPOIS do OutputPass; SMAA trabalha em linear → ANTES.
- `FXAAPass()` (não `ShaderPass(FXAAShader)` — a resolução vem do composer, com pixel ratio). `HalftonePass(params)` e `SMAAPass()` perderam os argumentos de tamanho no r175.
- `UnrealBloomPass` recebe a resolução CHEIA do canvas; quem redimensiona é `composer.setSize()`. E `renderToScreen` se controla no composer, não no pass.
- Nunca chamar `renderer.render()` depois de `composer.render()` na mesma cena — apaga a saída do composer.

### Shaders e materiais
- Sob WebGPURenderer, `ShaderMaterial`/`RawShaderMaterial` logam "not compatible" e `onBeforeCompile` não roda → usar node materials (`MeshBasicNodeMaterial` etc., de `three/webgpu`) e TSL (`three/tsl`).
- ShaderMaterial já compila como GLSL ES 3.00: NÃO setar `glslVersion: GLSL3` (remove o alias `gl_FragColor` e quebra o shader que o usa).
- Em shader customizado (WebGL), sem `#include <tonemapping_fragment>` + `#include <colorspace_fragment>` a saída nunca é codificada e os meios-tons saem escuros. O chunk `#include <output_fragment>` não existe mais → `#include <opaque_fragment>`.
- Renomeações TSL: `uniforms()` → `uniformArray()` (r168); `PI2` → `TWO_PI` (r181); `label()` → `setName()` (r179); `texture().uv()` → `texture().sample()` (r172); `screen()` → `blendScreen()` (r171); `viewportTopLeft` → `viewportUV` (r168); `directionToColor()` → `packNormalToRGB()` (r185); `rangeFog()` não existe → `fog(color, rangeFogFactor(near, far))`. O nó `time` do TSL já avança sozinho — nada de uniform alimentado por Timer.
- `positionLocal`, não `positionGeometry`, ao deslocar vértice em node material (o Local já carrega skinning, morphs, batching e instancing).
- `layers.set(1)` TIRA o mesh da layer 0 (onde câmera e luzes padrão vivem) → `layers.enable(1)`.
- Cubo de ambiente: esconder o mesh reflexivo (`mesh.visible = false`) antes de `cubeCamera.update(...)`, senão ele se renderiza no próprio mapa que amostra.
- ArrayCamera: viewport é em pixels do drawing buffer (× DPR no WebGLRenderer).
- `material.stencilMask` não existe → `stencilFuncMask` + `stencilWriteMask`, e o renderer precisa de `stencil: true` (buffer desligado por padrão).
- Blending Multiply/Subtractive exige `material.premultipliedAlpha = true`.
- Linha grossa não é `linewidth` (WebGL desenha 1 px sempre) → `Line2` + `LineGeometry` + `LineMaterial` de `three/addons/lines/`.
- three.js NÃO tem `ContactShadows` (é componente drei) → sombra de contato falsa com plano de gradiente radial.
- `RectAreaLightUniformsLib.init()` não é lido pelo WebGPURenderer → `THREE.RectAreaLightNode.setLTC(RectAreaLightTexturesLib.init())`.
- AnimationMixer: `mixer.update(delta)` ANTES de escrever pose manual no osso (o update sobrescreve o que foi setado antes). Track de morph é `NumberKeyframeTrack` com números, nunca String. `action.reset()` ≠ `clip.resetDuration()` (um rebobina a action; o outro só recalcula a duração do clip).

## Regras

- Declarar a versão alvo no topo de todo projeto three.js novo (comentário ou README): "three@0.186 via import map".
- Antes de depurar lógica de cena, rodar a tabela acima sobre o código — padrão antigo é a causa nº 1.
- Nada de `three/examples/jsm/`, `three.min.js` global, `sRGBEncoding`, `useLegacyLights`, `THREE.Clock` em código novo.
- Esta skill NÃO substitui as skills de design 3D do Felipe (3d-virtual-tour, texturas, céu, modelos) — ela é a camada de correção de API por baixo delas.

## Limites honestos

- Destilado das "Common Mistakes" e dos deltas documentados nas skills upstream score-0; a profundidade completa (exemplos por tópico) mora no repo CloudAI-X/threejs-skills (MIT) — consultar lá antes de escrever subsistema novo grande (shaders TSL, pipeline de assets).
- A tabela envelhece: releases pós-r186 podem renomear de novo. Ao subir a versão pinada, revisar esta skill contra o changelog da release.
- React Three Fiber e asset-pipeline ficaram de fora de propósito (CAUTION no scan) — cena em R3F pede revisão manual das versões (R3F 9.8 / drei 10.7 na data da fonte).

## Critérios de homologação (→ TESTED)

- Usar a tabela numa build real do Felipe (ex.: próxima cena do Olympus Residence ou hero do Zeus) com pelo menos 3 correções aplicadas ou 1 bug de release antiga diagnosticado por ela.
- Registrar a evidência (cena, correções, QC visual da cena renderizada) nesta seção.

## Evidências

- (vazia até o primeiro uso real)
