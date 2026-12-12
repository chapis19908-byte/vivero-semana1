SELECT codigo, produccion_inicial FROM lotes WHERE produccion_inicial<5000; --codigos con produccion inicial menor a 5000
SELECT codigo FROM lotes WHERE produccion_inicial < 6000; --codigos con lotes <6000
SELECT codigo FROM lotes WHERE produccion_inicial < 3000; --codigos con lotes <3000
SELECT codigo, especie, produccion_inicial, bajas,
produccion_inicial- bajas AS existencias,
ROUND (bajas * 100.0/produccion_inicial,2) AS mortalidad
FROM lotes; -- tabla con los datos codigo, especie,produccion inicial, bajas y los campos calculados existencias, y mortalidad
SELECT codigo,
ROUND (bajas * 100.0/produccion_inicial,2) AS mortalidad
FROM lotes WHERE mortalidad >8; -- lotes con mortalidad >8
SELECT codigo FROM lotes WHERE fecha_produccion < '2026-02-31'; --codigos con fecha antes de marzo
SELECT codigo,
ROUND (bajas * 100/produccion_inicial,2) AS mortalidad
FROM lotes WHERE mortalidad >8; -- cuando se pone 100 sin decimal, se redondea y elimina un registro
