-- Vivero Analytics - Semana 1
-- Tabla de prueba para practicar SQL (días 5 a 7).
-- Ejecútalo en DB Browser for SQLite: Nueva base de datos > pestaña "Ejecutar SQL" > pegar > Ejecutar.

DROP TABLE IF EXISTS lotes;

CREATE TABLE lotes (
    codigo             TEXT PRIMARY KEY,
    especie            TEXT NOT NULL,
    fecha_produccion   TEXT NOT NULL,
    produccion_inicial INTEGER NOT NULL,
    contenedor         TEXT NOT NULL,
    bajas              INTEGER NOT NULL
);

INSERT INTO lotes (codigo, especie, fecha_produccion, produccion_inicial, contenedor, bajas) VALUES
('EUC-2026-001', 'Eucalipto', '2026-01-15', 12000, 'tubete', 540),
('EUC-2026-002', 'Eucalipto', '2026-02-03', 9800, 'tubete', 610),
('EUC-2026-003', 'Eucalipto', '2026-03-20', 4500, 'charola', 395),
('TEC-2026-001', 'Teca', '2026-01-22', 6500, 'charola', 210),
('TEC-2026-002', 'Teca', '2026-04-10', 3200, 'charola', 290),
('MEL-2026-001', 'Melina', '2026-02-14', 7400, 'tubete', 180),
('MEL-2026-002', 'Melina', '2026-03-05', 4800, 'tubete', 520),
('MEL-2026-003', 'Melina', '2026-05-12', 8900, 'charola', 265),
('ACA-2026-001', 'Acacia', '2026-01-30', 5600, 'tubete', 150),
('ACA-2026-002', 'Acacia', '2026-04-25', 2900, 'charola', 340),
('EUC-2026-004', 'Eucalipto', '2026-06-08', 10500, 'tubete', 420),
('TEC-2026-003', 'Teca', '2026-06-18', 5100, 'charola', 130);

-- Prueba rápida: debe devolver 12
SELECT COUNT(*) AS total_lotes FROM lotes;
