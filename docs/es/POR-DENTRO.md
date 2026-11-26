# Por dentro

## Empezar

Este repositorio contiene el desensamblado comentado de **Trailblazer** de
Gremlin Graphics para MSX (1986, cinta). No contiene la cinta: la imagen del
`.cas` no se distribuye.

### Lo que hace falta

- `pasmo` — el ensamblador que reproduce la cinta
- `z80dasm` — el desensamblador con el que se genera el listado
- `python3` — las herramientas de `tools/`
- `make`
- Tu propia copia de la cinta, en la raíz y con el nombre `trailblazer.cas`

Son **38.458 bytes exactos** y su huella es:

    sha256  779b662747fdd04b641fbf898124611562d9913e570f5050b5d73580ce63cf50

Para comprobarla:

    make cinta

### Reproducirlo entero

    make

Eso encadena las cuatro cosas que importan:

| orden | qué hace | qué demuestra |
|---|---|---|
| `make listados` | genera los cinco `.asm` desde el trazado y las notas | que los listados no están escritos a mano |
| `make verify` | reensambla las cinco piezas, las vuelve a envolver y compara el sha256 | que el listado **es** la cinta |
| `make sanity` | comprueba el reparto de bytes | que no queda ni un byte sin explicar |
| `make test` | 40 comprobaciones | que lo que se publica se sostiene sobre los bytes |

La prueba que decide es `make verify`, y aquí tiene **dos pasos**: primero cada
pieza tiene que ensamblar y dar exactamente sus bytes, y luego, envolviéndolas
como las envuelve el `.cas` —el centinela de ocho bytes alineado, la cabecera
BIN del MSX para la primera, las cabeceritas del cargador propio para las otras
cuatro, el byte de sincronismo y el relleno de alineación—, tiene que salir el
fichero entero con su sha256.

El primer paso solo dice que los listados son consistentes con lo que les hemos
dado de comer. El segundo dice que lo que les hemos dado de comer es la cinta.

### Las cinco piezas

    pieza      carga en   ocupa        qué es
    cargador   0xD800       385 bytes  el cargador de cinta
    slots      0x9000       257 bytes  busca la RAM por las ranuras
    portada    0x8800      7169 bytes  la pantalla de carga
    datos      0x8800     10240 bytes  las catorce pistas
    juego      0x80E8     20248 bytes  el juego

`tools/cinta.py` las saca y las vuelve a montar, y avisa si el modelo de la
cinta no cuadra.

### Las cifras

    make densidad

    0 rutinas por debajo del 10 %, de 355
    en total: 3637 instrucciones, 1120 comentarios, 30,8 %

### Las imágenes

    make imagenes

Dibuja en `work/gfx/` la pantalla de carga, **las catorce pistas enteras**, la
tabla de filas, los patrones de sprite y la fuente. Ninguna es una captura: se
montan ejecutando en Python los mismos pasos que ejecuta el Z80.

### El emulador

    make emulador

Carga la cinta en openMSX, entra en el menú y arranca una partida, y vuelca la
VRAM, los 64 KB de RAM **y los ocho registros del VDP**. De ahí salió la
geometría de pantalla que usan los dibujos, que no está deducida sino medida.

Hay dos herramientas más para preguntarle cosas a la máquina cuando el análisis
estático se queda sin nada que mirar:

    tools/omsx_quien_lee.tcl     quién toca una zona de memoria, y desde dónde
    tools/omsx_quien_llama.tcl   quién entra en una rutina
    tools/omsx_muestrea.tcl      qué trozos del cargador se ejecutan de verdad

Con la primera se encontró quién lee la tabla de la perspectiva, que no aparece
escrita en ninguna instrucción. Con la tercera se descubrió que hay una rutina
del cargador que **no se ejecuta nunca**.

## La cinta

    fichero    trailblazer.cas
    tamaño     38.458 bytes
    sha256     779b662747fdd04b641fbf898124611562d9913e570f5050b5d73580ce63cf50
    máquina    MSX1
    editor     Gremlin Graphics, 1986
    original   Mr Chip Software (Shaun Southern, Commodore 64)

### Cómo está hecha

Un `.cas` no guarda la modulación: guarda **los bytes que el MSX habría leído**,
y marca dónde empieza cada bloque con un centinela de ocho bytes,
`1F A6 DE BA CC 13 7D 74`, siempre alineado a múltiplo de 8. Esa alineación es
lo que hace fiable el troceo: la misma secuencia dentro de los datos, si cae
desalineada, no es un separador.

Esta cinta tiene **dos capas**, y ahí está toda la gracia.

**La de fuera es la del MSX.** El primer bloque es una cabecera BIN de las de
siempre —diez bytes `0xD0` y seis de nombre, `Trail!`— y el segundo su cuerpo,
que se carga en `0xD800` y se ejecuta ahí. Eso es lo único que el BIOS carga a
su manera.

**La de dentro se la inventa el juego.** Los ocho bloques que quedan no llevan
cabecera de MSX: van de dos en dos, y el primero de cada pareja es una
cabecerita de ocho bytes:

    0xFE   dirección de carga (2, LE)   longitud (2, LE)   suma   00 00

Y el segundo empieza por otro byte suelto, `0xFF`, antes del contenido.

### Esos dos bytes no son datos: son el sincronismo

El cargador entra en su rutina de lectura **con el byte que espera ya en el
acumulador** —`ld a,0feh` en `0xD80D` para la cabecerita y `ld a,0ffh` en
`0xD81D` para el cuerpo— y no guarda nada hasta haberlo visto (`0xD87D`).
Además la cabecerita se lee pidiendo **cuatro bytes exactos** a `0xD8ED`
(`ld de,00004h`), así que de los ocho del bloque solo cuentan la dirección y la
longitud; el quinto es la suma de control y los dos últimos, relleno.

Cuadra a la perfección, y es lo que confirma la lectura: cada bloque de cuerpo
mide **1 + longitud + relleno**, y el relleno es justo lo que hace falta para
que el centinela siguiente caiga en múltiplo de ocho.

    cabecera             se carga en        y ocupa        el bloque mide
    FE 00 90 01 01 6E    0x9000..0x9100       257 bytes    264 = 1+257+6
    FE 00 88 01 1C 6B    0x8800..0xA400      7169 bytes    7176
    FE 00 88 00 28 5E    0x8800..0xAFFF     10240 bytes    10248
    FE E8 80 18 4F C1    0x80E8..0xCFFF     20248 bytes    20250

Sin descontar ese byte, la primera pieza empieza por un `rst 38h` que no pinta
nada. Descontándolo empieza por `di`, que es lo que tiene que hacer. **Las
cuatro arrancan con código limpio con este reparto y con ningún otro.**

### Las cinco piezas

| pieza | carga en | ocupa | qué es |
|---|---|---:|---|
| cargador | `0xD800` | 385 | el cargador de cinta |
| slots | `0x9000` | 257 | busca la RAM por las ranuras |
| portada | `0x8800` | 7.169 | la pantalla de carga |
| datos | `0x8800` | 10.240 | las catorce pistas |
| juego | `0x80E8` | 20.248 | el juego |

**Dos cargan en la misma dirección**, y la cuarta pasa por encima de las dos.
No es un error: la pantalla de carga se ve mientras se lee el resto, y de la
pieza de las pistas lo único que sobrevive son sus 0x2000 bytes de arriba, que
se copian a `0x6000` antes de que nadie los pise.

### El buscador de RAM

La segunda pieza, la de `0x9000`, son 82 bytes que hacen una sola cosa:
recorrer las cuatro ranuras y sus cuatro subranuras **probando a escribir en
`0x4000`** —leer, invertir los ocho bits, escribir y volver a leer—, y en cuanto
encuentran RAM dejan en `0xFFFE` el valor que hay que meter en el PPI para
tenerla puesta.

Ese `0xFFFE` es lo primero que leen las otras tres piezas: `ld a,(0fffeh) /
out (0a8h),a`. El juego necesita **RAM en todas las páginas**, y por eso no
puede quedarse con la ROM del BIOS visible.

### Los registros del VDP

Medidos en la máquina, no deducidos: `make emulador` vuelca los ocho.

| reg | valor | qué dice |
|---|---|---|
| R0 | `0x02` | modo 2 (SCREEN 2) |
| R1 | `0xE2` | 16 KB, pantalla encendida, interrupción activa, sprites de 16x16 |
| R2 | `0x06` | nombres en `0x1800` |
| R3 | `0xFF` | color: base `0x2000`, máscara `0x1FFF` |
| R4 | `0x03` | patrones: base `0x0000`, máscara `0x1FFF` |
| R5 | `0x36` | atributos de sprite en `0x1B00` |
| R6 | `0x07` | patrones de sprite en `0x3800` |
| R7 | `0x01` | borde negro |

Es la geometría normal de SCREEN 2. Conviene medirla y no suponerla: la primera
lectura de este desensamblado daba los volcados a `0x1800` por tabla de color,
y son la tabla de nombres.

### El reparto de los 38.299 bytes

| |bytes|%|
|---|---:|---:|
|código trazado|6.556|17,12|
|datos identificados|31.743|82,88|
|**sin explicar**|**0**|**0,00**|
|**total**|**38.299**|**100,00**|

Los otros 159 bytes del fichero son el envoltorio del `.cas`: centinelas,
cabeceras, sincronismos y relleno de alineación.

## El código

### La rutina que dibuja la pista se reescribe a sí misma

Es el corazón del juego y merece contarse despacio.

La pista en perspectiva no está dibujada en ninguna parte. El motor que la
pinta —`0x8C11` hacia arriba y `0x8C65` hacia abajo— es una tira de bloques
iguales:

    ld a,e / out (099h),a      ; la dirección de VRAM
    ld a,d / out (099h),a
    ld a,000h                  ; <- el byte de píxeles
    out (098h),a               ; y fuera

Ese `ld a,000h` **no lee el byte de ninguna parte: se lo escriben encima**. Por
cada fila, `0x8BAE` saca cinco bytes de la tabla de `0x7800`, los pasa por dos
tablas de traducción de 256 entradas —las que `0x890F` y `0x8920` montan en
`0xFB00` y `0xFC00` repitiendo ocho bytes treinta y dos veces— y mete el
resultado en los seis operandos de `0x8C2D`, `0x8C42`, `0x8C56`, `0x8C81`,
`0x8C95` y `0xC8A9`.

Hay un séptimo operando escrito a mano, el de `0x8C01`, que elige la página de
la tabla de perspectiva. Lo escribe `0x8998` al empezar la pista.

### La tabla de la perspectiva no aparece en ninguna instrucción

Los 3.570 bytes que van de `0xC20E` al final de la pieza no los apunta ningún
`ld hl,0Cxxxh`. La dirección se calcula: `0x8C14` hace

    ld a,e / and 007h / add a,a / or 0c0h / ld h,a

o sea **`0xC0` más el doble de los tres bits bajos de `e`**, que da las ocho
páginas pares `0xC0`, `0xC2` … `0xCE`.

Como el análisis estático se quedaba sin nada que mirar, se le preguntó a la
máquina: un punto de vigilancia de openMSX sobre `0xC20E..0xCFFF` con el juego
en marcha (`tools/omsx_quien_lee.tcl`) dice que la leen **exactamente siete
sitios**, `0x9632` y los seis de la rutina de dibujo.

Y `0x9629` usa **las mismas ocho páginas pares** para otra cosa: las copia de
256 en 256 a la RAM —saltando de dos en dos páginas con el doble `inc h` de
`0x9639`— y de ahí vuelca los 0x800 a la VRAM. Los mismos bytes sirven de tabla
y de patrones.

### Cinco bandas a cinco velocidades

El avance de la pista no calcula ninguna proyección. `0x8AD3` reparte la
pantalla en cinco bandas y repinta cada una a un ritmo distinto:

| banda | filas | se repinta |
|---|---:|---|
| la de delante | 32 | **dos veces** por paso |
| la segunda | 16 | una |
| la tercera | 16 | una de cada dos |
| la cuarta | 16 | una de cada cuatro |
| el horizonte | 16 | una de cada ocho |

Cinco contadores con su máscara —`and 001h`, `and 003h`, `and 007h`— y la
carretera se aleja. No hay división, ni tabla de perspectiva, ni una sola
multiplicación.

Y la altura de la bola se traduce a fila de pista con el mismo criterio, al
revés: `0x8E31` compara contra `0xB3`, `0x8E`, `0x64` y `0x3E` y devuelve 4, 3,
2, 1 o 0.

### Catorce pistas que no guardan casillas

Las catorce suman **3.494 filas** de cinco casillas, que serían 17.470 bytes.
Ocupan **3.494**.

La pieza de las pistas lleva 0x2000 bytes a la RAM en `0x6000`. De esos:

- los **últimos 0x800** son la tabla de filas: cinco casillas por fila, una
  detrás de otra, y ahí es donde `0x8BB9` va a buscar con `fila*5 + 0x7800`;
- los **0x1800 primeros** son las catorce pistas, y cada una es una lista de
  **índices** a esa tabla, cerrada con `0xFF`. Lo dice el bucle de `0x93A4`,
  que avanza pista a pista buscando ese `0xFF`.

Una pista de 219 filas ocupa 219 bytes porque las filas se repiten y basta con
nombrarlas.

### La interrupción, en modo 2

`0x88E4` la monta, y es de manual con un rodeo bonito:

1. `0xFD00..0xFDFF` se llena con `0xFE` —257 bytes de un golpe, con el
   `ld (hl),0feh` y el LDIR solapado de `0x88EE`—, y `ld i,a` con `a` = `0xFD`
   pone ahí la tabla de vectores;
2. el vector que sale de esa tabla es la word de `0xFDFE`, que vale `0xFEFE`;
3. y en `0xFEFE` se escribe… `0xFB18`, que como instrucción es `jr $-5`;
4. y en `0xFEFB` se escribe `0xC3` y detrás `0x9134`: `jp 09134h`.

El rodeo es el truco clásico para que la tabla de 257 bytes sea **un solo byte
repetido**. El destino de verdad es `0x9134`, y de ahí cuelga todo el juego: la
música, los mandos, el movimiento de la bola, el avance de la pista y el
pintado.

### Las estrellas

Hay dos clases, y ninguna se dibuja como un sprite.

Las del **fondo** son la pantalla entera desplazándose: `0x9BB1` mueve una fila
un píxel a la izquierda con **treinta y dos `rl (hl)` escritos uno detrás de
otro, sin bucle**, con el acarreo pasando de un byte al siguiente. Cada ocho
hay un `dec hl` en vez de un `dec l`, que es el salto a la banda de arriba. Y
solo se mueven una vez de cada ocho cuadros.

Las de **delante** son siete puntos con velocidad y aceleración propias
(`0x8F65`), que se abren hacia los bordes como si vinieran de frente: a cada
una se le suma su aceleración cada dos cuadros, y cuando se sale por el borde
vuelve al centro con parámetros nuevos.

**El color de cada punto sale del registro R**, el contador de refresco de la
DRAM, subido al nibble alto (`0x90DE`). No se decide: se toma.

### El dado

`0x908E` no tiene tabla. Coge la semilla, la pone en el byte alto, le resta dos
veces el mismo valor, cruza los dos bytes **y lo mezcla con el registro R**.
Como R va cambiando con cada instrucción que se ejecuta, dos partidas no salen
iguales aunque se arranque igual.

### Una rutina para las ochenta teclas

`0xBF62` recibe un código de tecla. De sus tres bits bajos saca **el número de
bit**, lo sube al hueco que le toca y le pega un `0x47`, que es el opcode de
`bit 0,a`. Y entonces **lo escribe en `0xBF85`**, que es la instrucción que va a
ejecutar dos líneas más abajo.

Sin tabla, sin bucle y sin ocho ramas.

Lo mismo hace `0x9695` con el color de una línea de texto: escribe un `or` con
el color encima de un `nop` (`0x9808`), y así el mismo bucle pinta encendido o
apagado sin ninguna comparación.

### El texto

Todas las cadenas llevan **el final marcado en el bit 7** de la última letra.
Por eso volcadas en crudo se ven pegadas unas a otras.

`(0xA41E)` es el puntero a la hoja de caracteres que usa la rutina de pintar
(`0x97D3`). El arranque lo deja en `0xBA2E`, que es la fuente normal, y
`0x9957` y `0x9973` lo cambian a otra hoja para un rótulo y lo devuelven.

## En el emulador

Aquí el emulador no es un adorno: es una **herramienta de medida**, y tres
cosas de este desensamblado no se habrían cerrado sin él.

### Cargar la cinta y volcarlo todo

    make emulador

Mete la cinta en openMSX, teclea `BLOAD"CAS:",R`, espera a que el PC lleve ocho
segundos dentro de `0x80E8..0xCFFF` y vuelca la VRAM, los 64 KB de RAM **y los
ocho registros del VDP**. Después entra en el menú y arranca una partida, y
vuelve a volcar.

Tarda unos 190 segundos emulados: son 38 KB de cinta a 1200 baudios, aunque
emulados a toda velocidad.

### El teclado no se lee con la BIOS

Y eso importa para automatizarlo. El `type` de openMSX inyecta la pulsación por
donde la lee el BASIC, y este juego **lee el teclado a mano por el PPI**
(`0xBF17` y `0xBF62`). La tecla que inyecta el BASIC dura menos que su barrido y
no se entera.

La salida es apretar la tecla **en la matriz** y mantenerla medio segundo:

    keymatrixdown 8 0x01          ; espacio
    after time 0.5 {keymatrixup 8 0x01}

El propio juego dice qué hay que pulsar: *Press any key for options* primero, y
ya en el menú, `3 : Play the game`.

### De ahí salió la geometría de pantalla

    R0 = 0x02   modo 2 (SCREEN 2)
    R1 = 0xE2   16 KB, pantalla on, interrupción on, sprites 16x16
    R2 = 0x06   nombres             en 0x1800
    R3 = 0xFF   colores   base 0x2000, máscara 0x1FFF
    R4 = 0x03   patrones  base 0x0000, máscara 0x1FFF
    R5 = 0x36   atributos de sprite en 0x1B00
    R6 = 0x07   patrones de sprite  en 0x3800
    R7 = 0x01   borde negro

Medirla y no suponerla no es manía: la primera lectura de este desensamblado
daba los volcados a `0x1800` por tabla de color, y son **la tabla de nombres**.
Con la geometría equivocada, los dibujos salen bien de forma y mal de sitio, y
eso no se ve mirándolos.

### Quién toca una zona de memoria

    tools/omsx_quien_lee.tcl

Pone un punto de vigilancia sobre un rango y anota el PC de cada lectura o
escritura. Se usa cuando el análisis estático se queda sin nada que mirar:
cuando la dirección **se calcula** y no aparece escrita en ninguna instrucción.

Con esto se cerró la **tabla de la perspectiva**. Los 3.570 bytes que van de
`0xC20E` al final no los apunta ningún `ld hl,0Cxxxh`, y no hay forma de
encontrarlos leyendo. Vigilando la zona con el juego en marcha salieron
**exactamente siete sitios**: `0x9632` y los seis de la rutina de dibujo.

### Quién entra en una rutina

    tools/omsx_quien_llama.tcl

Punto de ruptura en la rutina y a ver quién ha dejado la dirección de vuelta en
la pila. Se usó con seis rutinas a las que no llama nadie de forma visible: no
aparecen en ningún `call`, `jp` ni `ld hl,`, ni hay saltos relativos del código
trazado que caigan en ellas.

De las seis, **ninguna se ejecutó** en noventa segundos de partida. O son de
pantallas que la prueba no llegó a tocar —el fin de partida, la tabla de
récords— o son código muerto. El modo de trampas ya no vale como explicación:
no se puede alcanzar, y está medido en [Hallazgos](CURIOSIDADES.html). Las seis
están en [Preguntas abiertas](CURIOSIDADES.html).

También sirvió para lo contrario: confirmar que `0x8E4B` y `0x92D1`, a las que
se llega por un `ld hl,nn / push hl` y no por un `call`, **sí se ejecutan**.

### Qué trozos del cargador corren de verdad

    tools/omsx_muestrea.tcl

Cuatro mil muestras del PC mientras la cinta carga entera. No es tan exacto
como un punto de ruptura, pero para separar el código vivo del que no se toca
nunca sobra.

Con esto se descubrió que la rutina de `0xD8D5` —la que lee el bit de la cinta
a mano por el puerto `0xA2`— **no se ejecuta en ningún momento**: la carga de
verdad llama a TAPIN del BIOS. Es un cargador rápido que se quedó dentro.

### Y una afirmación que hubo que retirar

Antes de esa medida, este desensamblado decía que el cargador «se fabrica su
rutina de lectura en la pila y saca el bit del puerto 0xA2 a mano». Media
afirmación era cierta —el puente en la pila está ahí— y la otra media, falsa: el
puente no lee bits, **llama al BIOS**, y la rutina que lee bits no se usa.

Se corrigió en cuanto la máquina lo dijo.

### Trampas de Tcl ya pagadas en esta serie

- Nada de corchetes dentro de un `format`.
- El fichero binario, con `-translation binary`.
- `debug read_block`, que `debug save_to_file` no existe.
- Y en un manejador de punto de vigilancia, cuidado con leer variables que
  quizá no existan: la excepción se traga en silencio y el contador sube sin
  que se escriba nada en el registro.
