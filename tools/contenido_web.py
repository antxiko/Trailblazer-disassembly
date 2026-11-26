#!/usr/bin/env python3
"""El CONTENIDO de la portada: los hallazgos y los pies de la galeria.

Va aparte de make_web.py a proposito. make_web.py es el generador -la
plantilla, la maquetacion, el HTML- y no cambia de un juego al siguiente; esto
es lo unico que hay que reescribir entero en cada uno. Teniendolo separado no
hay que ir buscando los textos del juego anterior dentro del generador, que es
justo como se han colado los nombres equivocados otras veces.

Cada hallazgo es (titulo, html) y cada entrada de galeria
(fichero, pie en castellano, pie en ingles).

Todas las cifras de aqui estan medidas sobre esta cinta, con las herramientas
de tools/, y no copiadas de ningun otro proyecto.
"""


GALERIA = [
    ("rotulo.png",
     "La pantalla de carga, montada como la monta la cinta: los patrones "
     "deshaciendo su transposicion y el color estirado ocho a uno desde los "
     "0x300 bytes que lo guardan. Abajo a la derecha, en letra pequena, la "
     "unica firma de toda la cinta: <b>STEVE.</b>",
     "The loading screen, built the way the tape builds it: the patterns with "
     "their transposition undone and the colour stretched eight to one from "
     "the 0x300 bytes that hold it. Bottom right, in small type, the only "
     "signature anywhere on the tape: <b>STEVE.</b>"),

    ("pista-01.png",
     "La primera pista, EASY GOING, entera y tumbada: la salida a la "
     "izquierda. Azul es pista, negro agujero, verde acelera, rojo frena y "
     "blanco rebota. Son 219 filas de cinco casillas, y la cinta las guarda en "
     "219 bytes.",
     "The first track, EASY GOING, whole and laid on its side: the start is on "
     "the left. Blue is track, black is hole, green speeds up, red slows down "
     "and white bounces. It is 219 rows of five tiles, and the tape stores it "
     "in 219 bytes."),

    ("pista-14.png",
     "Y la ultima, LAST BUT NOT LEAST!, con la misma escala. La comparacion "
     "con la primera se ve de un vistazo: la dificultad no esta en el largo "
     "sino en cuantos agujeros hay por fila.",
     "And the last one, LAST BUT NOT LEAST!, at the same scale. Set against "
     "the first, the comparison speaks for itself: the difficulty is not in "
     "the length but in how many holes there are per row."),

    ("filas.png",
     "Las filas distintas de la tabla de 0x7800, las 176 primeras. Una pista "
     "no guarda casillas: guarda una lista de indices a esta tabla, y por eso "
     "catorce pistas de 3.494 filas caben en 3.494 bytes.",
     "The distinct rows in the table at 0x7800, the first 176 of them. A track "
     "does not store tiles: it stores a list of indices into this table, which "
     "is how fourteen tracks of 3,494 rows fit in 3,494 bytes."),

    ("sprites.png",
     "Los 0x400 bytes que el arranque vuelca a la VRAM: la bola, en las "
     "tallas que necesita la perspectiva, y sus mascaras. Cotejados contra la "
     "VRAM de openMSX: <b>cero bytes distintos</b>.",
     "The 0x400 bytes the startup code dumps into VRAM: the ball, in the sizes "
     "the perspective needs, and its masks. Checked against openMSX's VRAM: "
     "<b>zero bytes different</b>."),

    ("fuente.png",
     "La fuente del juego, de 0xBB25 a 0xBE0E. Es la hoja que el arranque deja "
     "en (0xA41E), el puntero del que tira la rutina de texto; para el rotulo "
     "grande de las opciones se cambia por otra y se devuelve.",
     "The game's font, from 0xBB25 to 0xBE0E. It is the sheet the startup code "
     "leaves in (0xA41E), the pointer the text routine works from; for the "
     "large caption in the options screen it is swapped for another and put "
     "back."),
]

NOMBRE = 'Trailblazer'

ANIO = 1986

REPOSITORIO = 'https://github.com/antxiko/Trailblazer-disassembly'
CODIGO = 6556
COMENTARIOS = 1120
DATOS = 31743
DENSIDAD = '30,8'
DENSIDAD_EN = '30.8'
ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,642px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n\n/* Aviso de trabajo en curso: tiene que verse antes que las cifras, porque un\n   100% mal leido hace mas dano que no ponerlo. */\n.aviso{background:#3a2a10;border-left:3px solid var(--oro);margin:1.5rem auto;\n  padding:1rem 1.2rem;max-width:900px;border-radius:4px}\n.aviso p{margin:0;color:var(--tinta);font-size:15px;line-height:1.65}\n.galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));\n  gap:1.5rem;margin:1.5rem 0}\n.galeria figure{margin:0}\n.galeria img{width:100%;height:auto;image-rendering:pixelated;\n  border:1px solid var(--linea);border-radius:3px}\n.galeria figcaption{color:var(--suave);font-size:13px;margin-top:.5rem}\naudio{display:block;width:100%;max-width:640px;margin:.75rem 0 1.5rem}\n'
INSTRUCCIONES = 3637
RUTINAS = 355

EDITOR = 'Gremlin Graphics'

PORTADA = {
    'es': dict(
        titulo='Trailblazer - desensamblado comentado',
        claim='Una pista en perspectiva que <b>no esta dibujada en ninguna parte</b>: la rutina que la pinta <b>se reescribe a si misma</b> cada fila con los pixeles que le tocan, y lo que hay guardado son catorce listas de indices a una tabla de filas. Cinco bandas repintadas a cinco velocidades distintas hacen la profundidad, y las estrellas del fondo se mueven con treinta y dos <code>rl (hl)</code> seguidos, sin bucle.',
        ficha=['Gremlin Graphics - <b>Mr Chip 1986</b>', 'MSX1 - <b>cinta</b>, 38.458 bytes', 'Cinco piezas, <b>un cargador propio</b>', 'Volcado <b>779b6627...</b>'],
        h_num='El cartucho en cifras',
        cifras=[('100 %', 'del binario explicado'), ('355', 'rutinas con nombre'), ('30,8 %', 'del listado comentado'), ('6.556', 'bytes de codigo'), ('31.743', 'bytes de datos'), ('0', 'bytes sin identificar')],
        pie_leg='Esto es trabajo de documentacion y preservacion: el codigo y los graficos siguen siendo de sus autores, de Mr Chip y de Gremlin Graphics, y la imagen de la cinta no se distribuye.',
        aviso='<b>Aqui no hay ninguna captura.</b> Todas las imagenes estan <b>dibujadas desde los bytes de la cinta</b>, ejecutando en Python los mismos pasos que hace el Z80: estirar el color comprimido, deshacer la transposicion de los patrones y recorrer las pistas fila a fila. El listado y las cifras se reproducen con <code>make</code>, y reensamblar las cinco piezas y volver a envolverlas devuelve <b>el .cas entero, byte a byte</b>.',
    ),
    'en': dict(
        titulo='Trailblazer - a commented disassembly',
        claim='A track in perspective that is <b>drawn nowhere at all</b>: the routine that paints it <b>rewrites itself</b> on every row with the pixels it needs, and what is stored are fourteen lists of indices into a table of rows. Five bands repainted at five different rates make the depth, and the starfield moves with thirty-two <code>rl (hl)</code> in a row, no loop.',
        ficha=['Gremlin Graphics - <b>Mr Chip 1986</b>', 'MSX1 - <b>tape</b>, 38,458 bytes', 'Five pieces, <b>its own loader</b>', 'Dump <b>779b6627...</b>'],
        h_num='The cartridge in numbers',
        cifras=[('100%', 'of the binary explained'), ('355', 'named routines'), ('30.8%', 'of the listing commented'), ('6,556', 'bytes of code'), ('31,743', 'bytes of data'), ('0', 'bytes unidentified')],
        pie_leg='This is documentation and preservation work: the code and artwork still belong to their authors, to Mr Chip and to Gremlin Graphics, and the tape image is not distributed.',
        aviso='<b>Not one capture here.</b> Every picture is <b>drawn from the bytes of the tape</b>, by running in Python the same steps the Z80 runs: stretching the compressed colour, undoing the transposition of the patterns and walking the tracks row by row. The listing and the numbers are reproducible with <code>make</code>, and reassembling the five pieces and wrapping them back up gives <b>the whole .cas, byte for byte</b>.',
    ),
}

# La portada: las cifras y el pie tal como estaban
for _i, _c in {'es': ([('100 %', 'del binario explicado'), ('355', 'rutinas con nombre'), ('30,8 %', 'del listado comentado'), ('6.556', 'bytes de codigo'), ('31.743', 'bytes de datos'), ('0', 'bytes sin identificar')], 'El cartucho en cifras', 'Esto es trabajo de documentacion y preservacion: el codigo y los graficos siguen siendo de sus autores, de Mr Chip y de Gremlin Graphics, y la imagen de la cinta no se distribuye.'), 'en': ([('100%', 'of the binary explained'), ('355', 'named routines'), ('30.8%', 'of the listing commented'), ('6,556', 'bytes of code'), ('31,743', 'bytes of data'), ('0', 'bytes unidentified')], 'The cartridge in numbers', 'This is documentation and preservation work: the code and artwork still belong to their authors, to Mr Chip and to Gremlin Graphics, and the tape image is not distributed.')}.items():
    PORTADA[_i]["cifras"] = _c[0]
    PORTADA[_i]["h_num"] = _c[1]
    PORTADA[_i]["pie_leg"] = _c[2]
PORTADA['es']['aviso'] = '<b>Aqui no hay ninguna captura.</b> Todas las imagenes estan <b>dibujadas desde los bytes de la cinta</b>, ejecutando en Python los mismos pasos que hace el Z80: estirar el color comprimido, deshacer la transposicion de los patrones y recorrer las pistas fila a fila. El listado y las cifras se reproducen con <code>make</code>, y reensamblar las cinco piezas y volver a envolverlas devuelve <b>el .cas entero, byte a byte</b>.'
PORTADA['en']['aviso'] = '<b>Not one capture here.</b> Every picture is <b>drawn from the bytes of the tape</b>, by running in Python the same steps the Z80 runs: stretching the compressed colour, undoing the transposition of the patterns and walking the tracks row by row. The listing and the numbers are reproducible with <code>make</code>, and reassembling the five pieces and wrapping them back up gives <b>the whole .cas, byte for byte</b>.'

PAGINAS = [
    [('THE-GAME.html', 'EL-JUEGO.html', 'The game', 'El juego',
      'what the game is and how it plays',
      'qu&eacute; es el juego y c&oacute;mo se juega'),
     ('THE-TRACKS.html', 'LAS-PISTAS.html', 'The 14 tracks', 'Las 14 pistas',
      'here are all fourteen tracks in the game, drawn from the bytes of the tape',
      'aqui estan las catorce pistas del juego, dibujadas desde los bytes de'),
     ('THE-PICTURES.html', 'LAS-IMAGENES.html', 'What the cartridge draws', 'Lo que el cartucho dibuja',
      'every picture drawn from the ROM, with its caption',
      'todas las im&aacute;genes dibujadas desde la ROM, con su pie')],
    [('CURIOSITIES.html', 'CURIOSIDADES.html', 'Curiosities', 'Curiosidades',
      'what turned up when taking it apart, and what is still open',
      'lo que apareci&oacute; al desmontarlo y lo que queda abierto')],
    [('UNDER-THE-HOOD.html', 'POR-DENTRO.html', 'Under the hood', 'Por dentro',
      'getting started, the cartridge, the code and the emulator',
      'empezar, el cartucho, el c&oacute;digo y el emulador')],
]

VIEJAS = {
    'FINDINGS.html': 'CURIOSITIES.html',
    'HALLAZGOS.html': 'CURIOSIDADES.html',
    'GETTING-STARTED.html': 'UNDER-THE-HOOD.html',
    'EMPEZAR.html': 'POR-DENTRO.html',
    'IN-THE-EMULATOR.html': 'UNDER-THE-HOOD.html',
    'EN-EL-EMULADOR.html': 'POR-DENTRO.html',
    'OPEN-QUESTIONS.html': 'CURIOSITIES.html',
    'PREGUNTAS-ABIERTAS.html': 'CURIOSIDADES.html',
    'THE-CARTRIDGE.html': 'UNDER-THE-HOOD.html',
    'EL-CARTUCHO.html': 'POR-DENTRO.html',
    'THE-CODE.html': 'UNDER-THE-HOOD.html',
    'EL-CODIGO.html': 'POR-DENTRO.html',
}

LOGOTIPO = 'rotulo.png'

PIE_LEGAL = {'es': '<em>Trailblazer</em> lo publico Gremlin Graphics para MSX en 1986, en cinta. El original es de <em>Mr Chip Software</em> y lo escribio Shaun Southern para el Commodore 64; esta version la firman Shaun Hollingworth, Colin Dooley, Peter Harrap, Chris Kerry y Greg Holmes. Todos los derechos sobre el juego siguen siendo de sus titulares. Este trabajo es de preservacion, estudio y documentacion, y la imagen del cartucho no se distribuye.', 'en': "<em>Trailblazer</em> was published by Gremlin Graphics for the MSX in 1986, on tape. The original is <em>Mr Chip Software</em>'s and was written by Shaun Southern for the Commodore 64; this version is credited to Shaun Hollingworth, Colin Dooley, Peter Harrap, Chris Kerry and Greg Holmes. All rights in the game remain with their holders. This is preservation, study and documentation work, and the cartridge image is not distributed."}
