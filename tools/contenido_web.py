#!/usr/bin/env python3
"""Lo que la web dice de ESTE cartucho: nombre, cifras, cabecera, hallazgos y
galeria. La maquinaria (md2html.py, make_web.py) no nombra ningun juego."""

NOMBRE = "Shalom: Knightmare III"
CATALOGO = "RC-754"
ANIO = 1987
REPOSITORIO = "https://github.com/antxiko/Shalom-disassembly"

# Las cifras del listado (make densidad y tools/presupuesto.py, 27d1030)
CODIGO = 54779
DATOS = 207365
RUTINAS = 3418
INSTRUCCIONES = 25581
COMENTARIOS = 10934

# Los bancos con codigo (los demas son datos)
BANCOS_CON_CODIGO = ("00", "01", "02", "03", "04", "06", "07", "08", "09", "10",
                     "11", "14", "21", "29")


def densidad(idioma):
    """El porcentaje comentado, con la coma o el punto de cada idioma."""
    d = "%.1f" % (100.0 * COMENTARIOS / INSTRUCCIONES)
    return d.replace(".", ",") if idioma == "es" else d


PIE_LEGAL = {
    "es": "<em>Shalom: Knightmare III</em> lo public&oacute; Konami para MSX "
          "en 1987; su n&uacute;mero de cat&aacute;logo es RC-754 y son 256 KB. "
          "Todos los derechos sobre el juego siguen siendo de sus titulares. "
          "Este trabajo es de preservaci&oacute;n, estudio y "
          "documentaci&oacute;n, y la imagen del cartucho no se distribuye.",
    "en": "<em>Shalom: Knightmare III</em> was published by Konami for the MSX "
          "in 1987; its catalogue number is RC-754 and it is 256 KB. All rights "
          "in the game remain with their holders. This is preservation, study "
          "and documentation work, and the cartridge image is not distributed.",
}

PORTADA = {
    "es": dict(
        titulo="Shalom: Knightmare III - desensamblado comentado",
        claim="El mundo de 512 salas y sus mazmorras, 268 personajes con su "
              "nombre, los nueve jefes, la historia en ocho vi&ntilde;etas, los "
              "902 textos en japon&eacute;s y 42 m&uacute;sicas. Todo dibujado "
              "y sacado desde la ROM.",
        ficha=["Konami - <b>(c) Konami 1987</b>",
               "Cartucho <b>RC-754</b>, MegaROM de 256 KB (Konami4, sin SCC)",
               "<b>MSX</b>", "Volcado japon&eacute;s <b>25f5adec...</b>"],
        aviso="<b>Aqu&iacute; no hay ninguna captura.</b> Todas las "
              "im&aacute;genes est&aacute;n <b>dibujadas desde los bytes de la "
              "ROM</b> con las tablas del cartucho. <b>El cotejo contra la VRAM "
              "de openMSX est&aacute; pendiente.</b> El listado se reensambla "
              "<b>byte a byte</b> con <code>make</code>.",
    ),
    "en": dict(
        titulo="Shalom: Knightmare III - a commented disassembly",
        claim="The 512-room world and its dungeons, 268 characters with their "
              "names, the nine bosses, the story in eight panels, the 902 "
              "Japanese texts and 42 tunes. All drawn and taken from the ROM.",
        ficha=["Konami - <b>(c) Konami 1987</b>",
               "An <b>RC-754</b> cartridge, a 256 KB MegaROM (Konami4, no SCC)",
               "<b>MSX</b>", "Japanese dump <b>25f5adec...</b>"],
        aviso="<b>Not one capture here.</b> Every picture is <b>drawn from the "
              "bytes of the ROM</b> with the cartridge's own tables. <b>The "
              "check against the openMSX VRAM is still to be done.</b> The "
              "listing reassembles <b>byte for byte</b> with <code>make</code>.",
    ),
}

LEIDO = {"es": "<p>Le&iacute;do en el c&oacute;digo.</p>", "en": "<p>Read in the code.</p>"}


# (imagen, pie en castellano, pie en ingles)
LOGOTIPO = "titulo.png"
GALERIA = [
    ("titulo.png",
     "La pantalla de t&iacute;tulo, montada desde la ROM (<code>p04:622B</code>).",
     "The title screen, built from the ROM (<code>p04:622B</code>)."),
    ("historia_7.png",
     "La historia: ocho vi&ntilde;etas que aparecen una por p&aacute;gina "
     "(<code>p04:7C71</code>, cortinilla <code>p00:4CD4</code>).",
     "The story: eight panels, one per page (<code>p04:7C71</code>, wipe "
     "<code>p00:4CD4</code>)."),
    ("escena_inicial.png",
     "La escena inicial con la opci&oacute;n 1 (<code>p04:671A</code>).",
     "The opening scene with option 1 (<code>p04:671A</code>)."),
    ("mundo_4.png",
     "El exterior: 32 x 16 salas, colocadas por sus vecinas "
     "(<code>p02:858C</code>), a un cuarto de tama&ntilde;o.",
     "The outside world: 32 x 16 rooms, placed by their neighbours "
     "(<code>p02:858C</code>), at a quarter size."),
    ("personaje.gif",
     "Shalom andando: tres sprites por fotograma (<code>p01:772A</code>), "
     "un dibujo cada 16 cuadros.",
     "Shalom walking: three sprites per frame (<code>p01:772A</code>), one "
     "drawing every 16 frames."),
    ("sala_0D0_con_personajes.png",
     "La plaza de la fuente con sus vecinos (<code>p07:8BC2</code>).",
     "The fountain square with its neighbours (<code>p07:8BC2</code>)."),
    ("personajes_de_las_salas.png",
     "Los 268 personajes que se ven, cada uno en su sala y con su nombre "
     "(<code>p08:A063</code>).",
     "The 268 visible characters, each in its room and with its name "
     "(<code>p08:A063</code>)."),
    ("accion_9.png",
     "El gran demonio Gog, el jefe de la escena 9 (<code>p11:A52A</code>).",
     "The great demon Gog, the boss of scene 9 (<code>p11:A52A</code>)."),
    ("marcador.png",
     "Las 17 vi&ntilde;etas del marcador (<code>p12:733E</code>).",
     "The 17 status-panel pictures (<code>p12:733E</code>)."),
]
ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,642px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n\n/* Aviso de trabajo en curso: tiene que verse antes que las cifras, porque un\n   100% mal leido hace mas dano que no ponerlo. */\n.aviso{background:#3a2a10;border-left:3px solid var(--oro);margin:1.5rem auto;\n  padding:1rem 1.2rem;max-width:900px;border-radius:4px}\n.aviso p{margin:0;color:var(--tinta);font-size:15px;line-height:1.65}\n.galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));\n  gap:1.5rem;margin:1.5rem 0}\n.galeria figure{margin:0}\n.galeria img{width:100%;height:auto;image-rendering:pixelated;\n  border:1px solid var(--linea);border-radius:3px}\n.galeria figcaption{color:var(--suave);font-size:13px;margin-top:.5rem}\naudio{display:block;width:100%;max-width:640px;margin:.75rem 0 1.5rem}\n'

EDITOR = 'Konami'

# La portada: las cifras y el pie tal como estaban
for _i, _c in {'es': ([('100 %', 'del binario explicado'), ('3.418', 'rutinas con nombre'), ('42,7 %', 'del listado comentado'), ('54.779', 'bytes de código'), ('207.365', 'bytes de datos'), ('0', 'bytes sin identificar')], 'El cartucho en cifras', 'Esto es trabajo de documentación y preservación: el código y los gráficos siguen siendo de sus autores y de Konami, y la imagen del cartucho no se distribuye.'), 'en': ([('100%', 'of the binary explained'), ('3,418', 'named routines'), ('42.7%', 'of the listing commented'), ('54,779', 'bytes of code'), ('207,365', 'bytes of data'), ('0', 'bytes unidentified')], 'The cartridge in numbers', 'This is documentation and preservation work: the code and artwork still belong to their authors and to Konami, and the cartridge image is not distributed.')}.items():
    PORTADA[_i]["cifras"] = _c[0]
    PORTADA[_i]["h_num"] = _c[1]
    PORTADA[_i]["pie_leg"] = _c[2]

PAGINAS = [
    [('THE-GAME.html', 'EL-JUEGO.html', 'The game', 'El juego',
      'what the game is and how it plays',
      'qu&eacute; es el juego y c&oacute;mo se juega'),
     ('THE-PICTURES.html', 'LAS-IMAGENES.html', 'What the cartridge draws', 'Lo que el cartucho dibuja',
      'every picture drawn from the ROM, with its caption',
      'todas las im&aacute;genes dibujadas desde la ROM, con su pie'),
     ('THE-MUSIC.html', 'LA-MUSICA.html', 'The music', 'La m&#250;sica',
      'the tunes, from its own sound engine',
      'las m&uacute;sicas, de su propio motor de sonido')],
    [('CURIOSITIES.html', 'CURIOSIDADES.html', 'Curiosities', 'Curiosidades',
      'what turned up when taking it apart, and what is still open',
      'lo que apareci&oacute; al desmontarlo y lo que queda abierto')],
    [('UNDER-THE-HOOD.html', 'POR-DENTRO.html', 'Under the hood', 'Por dentro',
      'getting started, the cartridge and the code',
      'empezar, el cartucho y el c&oacute;digo')],
]

VIEJAS = {
    'FINDINGS.html': 'CURIOSITIES.html',
    'HALLAZGOS.html': 'CURIOSIDADES.html',
    'GETTING-STARTED.html': 'UNDER-THE-HOOD.html',
    'EMPEZAR.html': 'POR-DENTRO.html',
    'OPEN-QUESTIONS.html': 'CURIOSITIES.html',
    'PREGUNTAS-ABIERTAS.html': 'CURIOSIDADES.html',
    'THE-CARTRIDGE.html': 'UNDER-THE-HOOD.html',
    'EL-CARTUCHO.html': 'POR-DENTRO.html',
    'THE-CODE.html': 'UNDER-THE-HOOD.html',
    'EL-CODIGO.html': 'POR-DENTRO.html',
}
