# Motor dos Shorts "TheBrian Pixels"

Como fazer um video novo (vertical 1080x1920, 30 fps, 28-32 s, pixel art, sem narracao, textos em portugues).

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

## Roteiro
Gancho nos 2 primeiros segundos, uma virada a cada ~4 s, surpresa no fim, ultima cena pede comentario. Sem marcas nem personagens de terceiros. Machucado sempre em tom de desenho, sem gore. Sem suicidio, autolesao, dietas ou drogas.

## Ja feitos (nao repetir)
Voce vs objetos (ovo, melancia, coco, tijolo, diamante); Voce vs objetos 2 (gelo, casco, bigorna, boleto); cortei o dedo; mao sua no chefao; olho arde jogando; quebrei o femur na moto; 24 horas sem dormir; guerra dentro de voce (3D).
