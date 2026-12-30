# Motor dos Shorts "TheBrian Pixels"

Como fazer um video novo (vertical 1080x1920, **60 fps**, 28-32 s, pixel art, sem narracao, textos em portugues).

## Passos
1. Trabalhe numa COPIA da pasta `motor/`, dentro de `motor/w` (os caminhos sao relativos). Precisa de Python (numpy, cv2, PIL, scipy, playwright), Google Chrome e ffmpeg. Nao instale nada.
2. Copie `mk8.py` para `mkN.py`: ele le `w5.html`, troca a funcao `draw(t)` e `initall()` e grava `wN.html` + `rwN.py`. `mk8.py`/`w8.html` = "24 horas sem dormir" (cenas do corpo, cerebro, quarto). `mk7.py`/`w7.html` = "Voce vs objetos 2" (socos, raio-X e osso quebrando em camera lenta). Leia os dois antes de escrever.
3. Em `rwN.py`, cada video tem uma letra K com SC (inicio das cenas, terminando em 99) e T (duracao). Use letra nova. Textos ficam em `over()`; `tw(texto)*z` tem de ser < 262 em telas de 270 px. Confira se cada letra/acento usado existe em GL.
4. `python3 rwN.py K pal` (paleta) e `python3 rwN.py K sheet teste.png 0.5 2 4 ...` (quadros). OLHE os quadros e corrija antes de renderizar.
5. Som: copie `s8.py` para `sN.py` (musica e efeitos feitos em codigo, sem voz). Mesma duracao T.
6. Render: `rwN.py K 0 META q1.mp4` e `rwN.py K META FIM q2.mp4` em paralelo; depois `ffmpeg -f concat -i l5.txt -i cN.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart saida.mp4`. Confira duracao e quadros do arquivo final.

## Personagem e desenho
- `me({e,m,open,lx,ly,rot,jit},t)`: e = tenso|feliz|choque|normal; m = feliz|choque|tenso|normal. Todos os personagens sao ele: cabelo cacheado, faixa branca, moletom preto.
- `mini(x,y,r,cor,humor,t)`: celulas com a cara dele (feliz|medo|bravo|dorme). `brc` = cerebro. `fist` = punho (`hurt`, `bdg` = curativo). `bn` = osso que quebra. `lids`/`you` = sono. `bgroom()` = quarto (exige `initall(){mkroom()}`). `inside()` = dentro do corpo. `slow()` = camera lenta em raio-X.
- Tons muito escuros viram contorno preto no sombreamento: use fundos coloridos.

## Estilo preferido (desde 29/12/2026): aventura em 60 fps
O Brian pediu este estilo. Use `mk9.py`/`w9.html`/`rw9.py`/`s9.py` ("Voce vs tamarutaca") como base:
- 60 fps: `rw9.py` ja grava com `-r 60` e quadro i/60; total de quadros = T*60. O mp4 deve ficar abaixo de 95 MB.
- `hero(x,y,s,pose,t,{rot})` = ele de corpo inteiro; poses `P0` (guarda), `PW` (arma o soco), `PP` (soco), `PF` (voa), `PC_` (atordoado); `pose(a,b,k)` mistura duas. `sea(t)` = cenario; `grid()` = tela de explicacao; `pow`, `bub`, `shfrag` = impacto.
- Cenas alternam luta em cenario colorido e explicacao em tela quadriculada. Placa de numeros no canto (`hud`) e palavras no ritmo (`KW`, 1 a 3 palavras por vez, som `tick` em cada uma).
- Camera lenta no golpe principal. Crie cenarios novos (floresta, deserto, vulcao, cidade...), nao repita o mar sempre.

## Roteiro
Gancho nos 2 primeiros segundos, uma virada a cada ~4 s, surpresa no fim, ultima cena pede comentario. Sem marcas nem personagens de terceiros. Machucado sempre em tom de desenho, sem gore. Sem suicidio, autolesao, dietas ou drogas.

## Ja feitos (nao repetir)
Voce vs objetos (ovo, melancia, coco, tijolo, diamante); Voce vs objetos 2 (gelo, casco, bigorna, boleto); cortei o dedo; mao sua no chefao; olho arde jogando; quebrei o femur na moto; 24 horas sem dormir; guerra dentro de voce (3D). voce vs tamarutaca (soco mais rapido do mar).

## Capa (pedido do Brian em 30/12/2026)
Ao agendar no Metricool, sempre mande `videoCoverMilliseconds` com o instante de um quadro forte: rosto dele inteiro, texto completo e legivel, sem estragar a surpresa do final. Olhe o quadro antes de escolher.
