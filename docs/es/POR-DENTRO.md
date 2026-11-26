# Por dentro

## Empezar

La ROM no se distribuye. Hace falta la japonesa (GoodMSX, sha256
`658ad7ef...`, 262.144 bytes) en la raíz del repositorio como `shalom.rom`.

```
make comprueba    # el sha256 de la ROM
make              # el listado, el reensamblado byte a byte, sanity y los tests
make verify       # solo el reensamblado: los 32 bancos tienen que dar la ROM
make test         # los tests
make densidad     # cuánto está comentado, banco a banco
make imagenes     # las imágenes de la web, desde la ROM (Python con PIL)
make musica       # los MP3 y las páginas de la música (Python con numpy y lameenc)
make web          # las páginas HTML
```

Hace falta `pasmo` para reensamblar y Python 3.

### Dónde está cada cosa

- `src/shalom_pNN.asm`: el listado de cada banco (p00 a p31).
- `src/pNN.notes`: las notas a mano de cada banco.
- `tools/anotaciones.py`: los nombres de las rutinas, de la RAM y de las fichas.
- `tools/`: las herramientas que dibujan y cotejan (ver [El código](POR-DENTRO.html)).

## El cartucho

Un MegaROM de 256 KB con el mapper de Konami sin SCC (Konami4): el banco 0 está
fijo en `0x4000` y `0x6000`, `0x8000` y `0xA000` eligen el banco de su ventana.
Son 32 bancos de 8 KB. En el cartucho no hay ninguna escritura a
`0x5000/0x7000/0x9000/0xB000`, las del SCC.

### El arranque

INIT en `0x41A3` pone el gancho H.STKE, que salta a `0x41B5`. La interrupción
(H.KEYI) va a `0x404C`: pone los bancos 29-30-31 y corre la música
(`p29:6449`) y, si no está ya dentro, el cuadro del juego.

### Los repartos de bancos

Las rutinas de `p00:40F9-414F` ponen los bancos de tres en tres: 1-2-3, 4-5-6,
7-8 (en `0x8000` y `0xA000`), 9-10-11, 12-13-14, 15-16-17, 18-19-20, 21-22-23,
24-25-26 y 27-28; el sonido usa 29-30-31.

### Qué hay en cada banco

| Bancos | Qué |
|---|---|
| 0 | el núcleo: mapper, pantalla, textos, salas, sonido |
| 1-3 | estados del juego, el personaje, eventos y respuestas, grabar |
| 4-6 | rótulo, título, historia, escena inicial, la fuente, menús |
| 7-8 | los personajes de las salas |
| 9-11 | dibujos de las salas, las escenas de acción y sus jefes |
| 12-14 | fichas de las salas, marcador, contraseña |
| 15-17 | el mapa de las salas 0x000-0x1FF |
| 18-20 | sprites, salas 0x200 en adelante, gráficos de las escenas |
| 21-28 | los textos y gráficos de las escenas 1-4 |
| 29-31 | el motor de sonido y la música |

### Los estados

`p01:64DF`: 0 rótulo, 1 título, 2 demo (guion `p11:BD12`), 3 y 4 la partida
(nombres, carga, escena inicial), 5 el juego, 6 un final, 7 vuelta, 8 el final
del juego (`p09:6C23`).

### Los mandos

`0xE008`: bits 0-3 los cursores, 4 disparo o espacio, 5 botón 2 o M (menú), 6
RETURN, 7 F5 (calla el sonido de las letras, `0xF0FA`).

### Grabar

Contraseña (banco 14), cinta (BIOS `00E1-00F0`), disco (BDOS `0x0F`, `0x16`,
`0x10`, `0x1A`, `0x26`, `0x27`, `p03:BCC4`) y otro cartucho con «YZ» en
`0x4010` (`p01:60CB`, le habla por `0x8000`).

## El código

El listado se reensambla byte a byte con `make verify`: los 32 bancos dan la
ROM entera. Está todo explicado (código o datos con quien los lee) y el 42,7 %
de las instrucciones lleva comentario; ninguna rutina queda por debajo del 10 %
y no hay ningún `call` a una rutina sin nombre.

### Cómo está hecho

- `tools/bancos.py` traza el cartucho entero llevando la cuenta de qué banco
  hay en cada ventana; de ahí salen las entradas de cada banco.
- `tools/anotaciones.py` tiene los nombres de las rutinas, de la RAM y de las
  fichas (personaje, actores, objetos, proyectiles, canales de sonido).
- `src/pNN.notes`: las notas a mano de cada banco.

### Lo que dibuja (desde las tablas, con código nuestro)

| Herramienta | Qué |
|---|---|
| `pantalla.py` | la VRAM: RLE, tercios y la imagen con la paleta del TMS9918 |
| `titulo.py` | el rótulo y el título |
| `salas.py`, `mundo.py` | cada sala y el mundo |
| `personajes.py` | Shalom y su GIF |
| `actores.py` | los personajes de las salas |
| `historia.py`, `escena.py` | la historia y la escena inicial |
| `accion.py` | las escenas de acción y sus jefes |
| `marcador.py` | las viñetas del marcador |
| `textos.py` | los textos con la tabla de la fuente |
| `musica.py` | la música, ejecutando el motor del cartucho |
| `imagenes.py` | todas las imágenes de la web |

### Lo que coteja (no dibuja)

- `coteja_actores.py`: ejecuta `crea_actor` en `tools/z80run.py` y compara el
  fotograma con el leído: 300 de 302.
- `coteja_psg.py` y `omsx_psg.tcl`: la música contra openMSX.

## Código compartido con otros cartuchos de Konami

Este desensamblado se ha comparado, instrucción por instrucción, con
todos los demás de Konami de la serie. Cuenta un bloque cuando las
mismas instrucciones, al menos seis desde una etiqueta hasta su `ret`
o su salto sin condición, están en los dos cartuchos; las direcciones
no se miran, porque cambian de un cartucho a otro. De los otros 57,
**48** tienen al menos un bloque en común con este; estos son los
que más comparten:

| Cartucho | Bloques | Instrucciones | Por ejemplo (aquí = allí) |
|---|---:|---:|---|
| [Konami’s Game Master 2](https://antxiko.github.io/GameMaster2-disassembly/es/) | 67 | 917 | `mezclador` (p29:6C07) = `sonido_mezclador` |
| [King's Valley II](https://antxiko.github.io/KingsValley2-disassembly/es/) | 54 | 735 | `orden_eb` (p29:69C0) |
| [Salamander - Operation X](https://antxiko.github.io/Salamander-disassembly/es/) | 49 | 614 | `bytes_a_vram` (p00:59C2) = `lista_a_vram` |
| [Parodius](https://antxiko.github.io/Parodius-disassembly/es/) | 45 | 567 | `arranca_canal` (p29:60C0) = `carga_canal` |
| [Hai no Majutsushi - Mahjong 2](https://antxiko.github.io/Majutsushi-disassembly/es/) | 43 | 553 | `cartucho_en_8000` (p00:40BD) |
| [The Pro Yakyuu Gekitotsu Pennant Race](https://antxiko.github.io/PennantRace-disassembly/es/) | 43 | 539 | `cartucho_en_8000` (p00:40BD) = `cartucho_en_pagina_2` |
| [Nemesis 3 - The Eve of Destruction](https://antxiko.github.io/Nemesis3-disassembly/es/) | 41 | 521 | `cartucho_en_8000` (p00:40BD) |
| [F-1 Spirit — The Way to Formula 1](https://antxiko.github.io/F1Spirit-disassembly/es/) | 35 | 395 | `arranca_canal` (p29:60C0) = `SONIDO_CANAL` |
| [Nemesis 2](https://antxiko.github.io/Nemesis2-disassembly/es/) | 34 | 403 | `envolvente_al_psg` (p29:6BD9) = `envolvente_del_psg` |
| [Gekitotsu Pennant Race 2](https://antxiko.github.io/PennantRace2-disassembly/es/) | 31 | 401 | `orden_eb` (p29:69C0) |

La matriz entera, los 58 cartuchos entre sí, está en
[Las rutinas](https://antxiko.github.io/MSX-disassembly-database/es/LAS-RUTINAS.html) de la base de datos de la
serie, con el método y el programa que la mide.
