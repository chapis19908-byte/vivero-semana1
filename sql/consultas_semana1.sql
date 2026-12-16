SELECT codigo, produccion_inicial FROM lotes WHERE produccion_inicial<5000; --codigos con produccion inicial menor a 5000
SELECT codigo FROM lotes WHERE produccion_inicial < 6000; --codigos con lotes <6000
SELECT codigo FROM lotes WHERE produccion_inicial < 3000; --codigos con lotes <3000
SELECT DISTINCT especie FROM lotes; --selecciona las especies unicas
SELECT DISTINCT contenedor FROM lotes; --selecciona los contenedores unicos
SELECT codigo, especie, produccion_inicial, bajas,
produccion_inicial- bajas AS existencias,
ROUND (bajas * 100.0/produccion_inicial,2) AS mortalidad
FROM lotes; -- tabla con los datos codigo, especie,produccion inicial, bajas y los campos calculados existencias, y mortalidad
SELECT codigo,
ROUND (bajas * 100.0/produccion_inicial,2) AS mortalidad
FROM lotes WHERE  bajas * 100.0 / produccion_inicial > 8; -- lotes con mortalidad >8
SELECT codigo FROM lotes WHERE fecha_produccion < '2026-03-01'; --codigos con fecha antes de marzo
SELECT codigo,
ROUND (bajas * 100/produccion_inicial,2) AS mortalidad
FROM lotes WHERE bajas * 100.0 / produccion_inicial > 8; -- la division es entera y se truncan los decimales por lo que elimina un registro

-- Lotes en charola con más de 300 bajas
SELECT codigo FROM lotes
WHERE contenedor='charola' AND bajas >300;

--Lotes producidos antes de febrero o a partir de junio de 2026
SELECT COUNT(*) AS lotes FROM lotes
WHERE fecha_produccion < '2026-02-01' OR fecha_produccion >= '2026-06-01';

--Lotes que no son de eucalipto ni de teca, con más de 5,000 plantas
SELECT codigo FROM lotes
WHERE NOT (especie = 'Teca' OR especie = 'Eucalipto') AND produccion_inicial > 5000;

--Los 3 lotes en tubete más recientes
SELECT codigo FROM lotes
WHERE contenedor = 'tubete'
ORDER BY fecha_produccion DESC
LIMIT 3;

-- Lotes, producción total y promedio por contenedor
SELECT contenedor, count(*) AS lotes, SUM(produccion_inicial) AS produccion,
AVG(produccion_inicial) AS promedio
FROM lotes
GROUP BY contenedor;

--El mayor número de bajas registrado en cada especie, de mayor a menor
SELECT especie, MAX(bajas) AS max_bajas
FROM lotes
GROUP BY especie
ORDER BY max_bajas DESC;

-- Mortalidad por contenedor
SELECT contenedor,
ROUND(SUM(bajas) * 100.0 / SUM(produccion_inicial),2) AS mortalidad
FROM lotes
GROUP BY contenedor;

-- Cuántos lotes de 5,000 plantas o más tiene cada especie
SELECT especie, COUNT(*) AS lotes
FROM lotes
WHERE produccion_inicial >= 5000
GROUP BY especie
ORDER BY lotes DESC;

--Estadisticas globales (produccion, bajas, mortalidad y promedio)
SELECT SUM(produccion_inicial) AS produccion_global,
SUM(bajas) AS baja_global,
ROUND(100.0*SUM(bajas)/SUM(produccion_inicial),2) AS mortalidad,
ROUND(AVG(produccion_inicial),2) AS promedio
FROM lotes;

-- obtener especies
SELECT especie FROM lotes GROUP BY especie;

-- lotes con produccion <= 5000
SELECT codigo, produccion_inicial FROM lotes
WHERE produccion_inicial <= 5000
ORDER BY produccion_inicial ASC;

-- Lotes >= 8000 y  con tubete
SELECT codigo FROM lotes
WHERE contenedor = 'tubete' AND produccion_inicial >= 8000;

-- Lotes con mortalidad alta > 8%
SELECT codigo, ROUND(100.0*bajas/produccion_inicial,2) AS mortalidad
FROM lotes
WHERE 100.0*bajas/produccion_inicial >8;

--Top 3 mortalidad
SELECT codigo, ROUND(100.0*bajas/produccion_inicial,2) AS mortalidad
FROM lotes
ORDER BY mortalidad DESC
LIMIT 3;

--Resumen por especie
SELECT especie, COUNT(*) AS lotes,
SUM(produccion_inicial) AS produccion_e,
SUM(bajas) AS bajas_e,
ROUND(AVG(produccion_inicial),2) AS promedio,
ROUND(100.0*SUM(bajas) / SUM(produccion_inicial),2) AS mortalidad_e
FROM lotes
GROUP BY especie;

-- Produccion por mes
SELECT substr(fecha_produccion, 1, 7) AS mes, SUM(produccion_inicial) AS produccion
FROM lotes
GROUP BY substr(fecha_produccion, 1, 7);

