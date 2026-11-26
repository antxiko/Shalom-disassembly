# Curiosidades

## Hallazgos

Todo leído en el código.

### Una capa que para la mitad de los golpes

En las escenas de acción cada golpe quita un punto de vida y se empieza con 20
(`p11:A7C5`). Si se lleva el objeto 11, la capa (マント), solo cuenta un golpe
de cada dos (`p11:A7B8`, contador `0xE3B4`).

### La contraseña es la partida entera

Los 62 bytes de la partida (desde `0xEB40`) más un CRC-16 (polinomio `0xA001`,
`p14:BBAD`), todo mezclado con una clave: 130 letras (`p14:BAAC`). Si el CRC no
cuadra, no se carga (`p14:BCEA`).

### Graba en otro cartucho

Además de cinta y disco, busca en las ranuras un cartucho con «YZ» en `0x4010`
y le habla por `0x8000` (`p01:60CB`).

### En la historia, el protagonista eres tú

La historia pone «あなた» («tú») como primer nombre antes de presentar a los
personajes (`p04:6E5D`).

### Los jefes se dibujan con fichas

Ninguno de los nueve es un sprite: se pintan en la pantalla de nombres al
aparecer. El de la escena 1 baja fila a fila hasta su sitio (`p10:8E0D`).

## Preguntas abiertas

- **El árbol de respuestas de la escena inicial**: los mensajes están, pero no
  qué respuesta va con cada opción.
- **Los objetos 13-24** se llaman todos あける en `p04:7A15`.
- **20 tipos de personaje** se borran al crearlos con las banderas de la
  historia a cero: su fotograma sale solo de leer su rutina.
- **Cinco músicas** (0x2C, 0x38, 0x3C, 0x3D y 0x5B) no las pide ninguna rutina
  del listado, y la 0x60 no vuelve al principio en 25 minutos.
- **Las escenas de acción** se montan sobre la sala de la que se viene; aquí
  parten de una pantalla vacía.
- **El cotejo de la VRAM** contra openMSX está pendiente.
