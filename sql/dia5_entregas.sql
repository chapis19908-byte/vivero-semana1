SELECT * FROM lotes; --selecciona todas las entregas
SELECT fecha, codigo_lote, cantidad FROM entregas WHERE destino="Predio El Mirador"; --registros con destino predio "el mirador"
SELECT * FROM entregas WHERE cantidad>=3000; --entregas = o > 3000
SELECT DISTINCT destino FROM entregas; --selecciona los destinos unicos
SELECT * FROM entregas WHERE fecha BETWEEN '2026-08-01' AND '2026-08-31'; --entregas de agosto
SELECT * FROM entregas WHERE codigo_lote IN ('EUC-2026-001','TEC-2026-001'); --Entregas de los lotes EUC-2026-001 y TEC-2026-001
SELECT codigo_lote FROM entregas WHERE especie LIKE 'Melina'; --codigo que contienen melina en especie
SELECT codigo_lote, cantidad, cantidad/54 AS charolas
FROM entregas
WHERE destino <> 'Predio El Mirador'; -- Cant de charolas completas que no son al predio mirador
--- cuando se buscan los registros con destino ="eucalipto" manda 0 registros, no
--lo encontro porque se distinguen mayusculas de minisculas