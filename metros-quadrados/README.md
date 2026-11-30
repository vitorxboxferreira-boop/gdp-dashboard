# Metros Quadrados (antigo Terra Cúbica) — v3.1

Jogo de blocos em WebGL num único arquivo (`index.html`), agora com uma **cidade pré-determinada e toda mobiliada** no centro do mundo.

- **Jogar no navegador:** abra `index.html` (funciona offline; as fontes estão embutidas).
- **Android:** instale `MetrosQuadrados-v3.1.apk`.

## O que tem na cidade
4×4 quadras com ruas, calçadas, faixas de pedestre, postes e carros estacionados:
46 casas mobiliadas (sala, cozinha, banheiro, quarto), 2 prédios de 5 andares com 20 apartamentos e escadas,
mercado, padaria, lanchonete e uma praça com fonte, bancos e calçadão de pedra portuguesa. Moradores andam pelas calçadas.

## Móveis (45 modelos)
Sala, cozinha, banheiro, quarto e cidade — sofá, poltrona, TV, rack, geladeira, fogão, pia, micro-ondas, privada, box,
máquina de lavar, cama de casal, guarda-roupa, escrivaninha, notebook, carros, etc. Ficam no inventário (E / ☰) por cômodo
e viram de frente para o jogador ao serem colocados.

## Como gerar de novo
- `ferramentas/patch.py terra-cubica-original.html index.html` e depois `ferramentas/patch2.py index.html` (v2.1) , `ferramentas/patch3.py index.html` (v2.2: física) , `ferramentas/patch4.py index.html` (v2.3: carros) , `ferramentas/patch5.py index.html` (v2.4: moradores) , `ferramentas/patch6.py index.html` (v2.5: móveis assentados) , `ferramentas/patch7.py index.html` (v2.6: atacado) , `ferramentas/patch8.py index.html` (v2.7: estádios) e `ferramentas/patch9.py index.html` (v2.8: Beira-Rio com folhas, Atacadão laranja, GRÊMIO na arena) aplicam todas as mudanças sobre o original.
- APK: `cd android && gradle assembleRelease` (copia o `index.html` para o APK automaticamente).
- `ferramentas/icon.js` e `ferramentas/cover.js` geram ícone e capa (pasta `arte/`).
