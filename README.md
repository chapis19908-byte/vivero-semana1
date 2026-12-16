# Reporte de lotes de vivero · Semana 1

Programa en Python que resume la producción y la mortalidad de un vivero forestal, con consultas SQL que calculan los mismos indicadores para comprobarlos por una segunda vía.

Es el primer entregable de **Vivero Analytics**, un proyecto de 12 semanas de análisis de datos de producción de vivero.

> Los datos son ficticios. No corresponden a ninguna empresa.

## Qué preguntas responde

- ¿Cuántas plantas se produjeron y cuántas se perdieron?
- ¿Qué especies y qué lotes tienen mayor mortalidad?
- ¿Qué lotes son pequeños, medianos o grandes?
- ¿Cómo se repartió la producción por mes?

## Estructura

```text
SemanaUno/
├── README.md
├── diagnostico_lotes.py
├── lotes_semana1.py
├── sql/
│   ├── crear_tabla_lotes.sql
│   └── consultas_semana1.sql
├── dia1_estructuras.py
├── dia2_ciclos.py
├── dia3_funciones.py
├── dia4_recorridosyestadisticas.py
└── entregas_dia4.py
```

**Proyecto de la semana**

| Archivo | Contenido |
| --- | --- |
| `diagnostico_lotes.py` | Programa principal: funciones de cálculo, pruebas con `assert` e impresión del reporte |
| `lotes_semana1.py` | Datos de 12 lotes: código, especie, fecha, producción inicial, contenedor y bajas |
| `sql/crear_tabla_lotes.sql` | Crea la tabla `lotes` en SQLite y carga los mismos 12 lotes |
| `sql/consultas_semana1.sql` | Ejercicios de SQL: filtros, orden y agrupaciones, incluidos los indicadores del reporte |

**Ejercicios diarios**

| Archivo | Tema |
| --- | --- |
| `dia1_estructuras.py` | Estructuras de datos |
| `dia2_ciclos.py` | Ciclos |
| `dia3_funciones.py` | Funciones |
| `dia4_recorridosyestadisticas.py` | Recorridos y estadísticas |
| `entregas_dia4.py` | Datos de entregas_dia 4 |

## Requerimientos

- Python 3.13 (probado en 3.13.15). Solo usa la biblioteca estándar: no hay paquetes que instalar.
- [DB Browser for SQLite](https://sqlitebrowser.org/), solo para las consultas SQL.

## Cómo ejecutarlo

**Reporte en Python**

```bash
python diagnostico_lotes.py
```

Primero se ejecutan las pruebas. Si todas pasan, se imprime el reporte.

**Consultas SQL**

1. Crea una base de datos nueva en DB Browser.
2. En la pestaña *Ejecutar SQL*, ejecuta `sql/crear_tabla_lotes.sql`.
3. Guarda los cambios.
4. Abre `sql/consultas_semana1.sql` y ejecuta las consultas.

## Ejemplo de salida

```text
=== ESTADÍSTICAS GLOBALES ===
Medición                 Global
-------------------------------
Producción total         81,200
Bajas totales             4,050
Mortalidad %               4.99
Promedio por lote      6,766.67
Mediana                6,050.00
Desv. estándar         2,959.83

=== ESTADÍSTICAS POR ESPECIE ===
Especie     Lotes  Producción   Bajas   Promedio    Mediana  Desv. est.  Mort. %
--------------------------------------------------------------------------------
Acacia          2       8,500     490   4,250.00   4,250.00    1,909.19     5.76
Eucalipto       4      36,800   1,965   9,200.00  10,150.00    3,264.97     5.34
Melina          3      21,100     965   7,033.33   7,400.00    2,074.45     4.57
Teca            3      14,800     630   4,933.33   5,100.00    1,656.30     4.26
```

## Hallazgos

1. **La mortalidad se concentra en los lotes pequeños.** Los 4 lotes de menos de 5,000 plantas son también los 4 que superan el 8 % de mortalidad. Reúnen el 19 % de la producción y el 38 % de las bajas.
2. **Acacia tiene la mortalidad más alta (5.76 %)**, pero el resultado depende de un solo lote: ACA-2026-002 llega a 11.72 % y el otro se queda en 2.68 %.
3. **Más bajas no significa más mortalidad.** EUC-2026-002 tiene el mayor número de bajas (610), pero con 9,800 plantas su mortalidad es de 6.22 %.

**Qué revisaría primero en campo:** empezaría por los 4 lotes pequeños, porque concentran la mortalidad más alta. Revisaría las condiciones del invernadero donde está cada uno y cómo se supervisó su manejo, para saber si comparten una misma causa.

**Límite del análisis:** son 12 lotes ficticios. Muestran una relación entre tamaño y mortalidad, no su causa. Tampoco registran el invernadero ni el responsable de cada lote, datos necesarios para comprobar lo anterior.

## Decisiones técnicas

- **Mortalidad por grupo:** se suman bajas y producción antes de dividir. Promediar los porcentajes daría el mismo peso a un lote chico que a uno grande.
- **Casos sin datos:** un lote con producción 0 muestra `-` y una lista vacía no detiene el reporte.
- **Cálculo y presentación separados:** unas funciones calculan y otras imprimen, para poder probar y reutilizar los cálculos.

## Siguiente paso

Leer los lotes desde un archivo CSV y validar cada registro (semana 2).