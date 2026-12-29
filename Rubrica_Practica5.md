# Rúbrica — Práctica 5 (Ceros de polinomios en física)

- **Alumno:** Angel Damián Martínez Vera
- **Repositorio:** Practica1-Fisica_Computacional
- **Fecha de revisión:** 28 de diciembre de 2026

Revisión de la Práctica 5

## Resultado de las pruebas automáticas

Corrí `pruebas_practica_05.py` con tu `polinomios_fisica.py` y tu `fiscomp`, acomodados en la estructura del repositorio del curso. La tabla resume cuántas pruebas pasaron en cada grupo; en "Detalle" anoto qué falló.

| Grupo de pruebas | Ejercicio | Pasaron | Detalle |
| --- | --- | --- | --- |
| `TestHermite` | 1 | 4/5 | Fallaron: `raices_hermite`. |
| `TestVanDerWaals` | 2 | 0/4 | Fallaron: coeficientes, punto crítico, tres raíces reales, una raíz real. |
| `TestLagrange` | 3 | 2/2 |  |
| `TestCadena` | 4 | 3/4 | Fallaron: `eigenvalores_cadena`. |
| `TestScript` | Todos | 1/1 |  |

## Ejercicio 1 — Los nodos del oscilador armónico cuántico — 30 pts

| Criterio | Máx | Obt. |
| --- | ---: | ---: |
| 1a: `hermite(n, x)` con la recurrencia, regresando `H_n` y `H_n'` | 4 | 4 |
| 1b: `cotas_hermite(n)` con las cotas de la ec. 5.147 | 3 | 3 |
| 1d: `raices_hermite(n)` con `ridders`, en orden creciente, y el `ValueError` sin atrapar | 7 | 2 |
| 1e: `coeficientes_hermite(n)` | 3 | 3 |
| Bloque principal: el intento con Newton (1c), la tabla con la mayor raíz y `sqrt(2n + 1)` hasta encontrar dónde falla (1d) y la comparación con la matriz compañera (1e) | 6 | 4 |
| Respuestas a las tres preguntas | 7 | 0 |
| **Subtotal Ejercicio 1** | **30** | **16** |

**Observaciones**
- Tus raíces de `H_5` no coinciden con las esperadas.
- No encontré respuestas a las preguntas de ningún ejercicio.

## Ejercicio 2 — Van der Waals: líquido y gas del metano — 25 pts

| Criterio | Máx | Obt. |
| --- | ---: | ---: |
| 2a: `coeficientes_van_der_waals(P, T)` | 3 | 1.5 |
| 2a: `volumenes_van_der_waals(P, T)` regresa solo las raíces reales, en orden | 7 | 3.5 |
| 2c: `punto_critico()` | 2 | 1 |
| Bloque principal: los dos casos con `raices_por_deflacion` y con la matriz compañera (2b), y la tabla cerca del punto crítico (2c) | 5 | 3 |
| Respuestas a las tres preguntas | 8 | 0 |
| **Subtotal Ejercicio 2** | **25** | **9** |

**Observaciones**
- Usaste `a = 2.283` y `R = 0.082057`, pero las constantes de `motivacion.py` son `a = 2.253` y `R = 0.08206`; por eso tus coeficientes, tus volúmenes y tu `T_c` no coinciden con los valores de referencia. Como tus fórmulas están bien, te di la mitad del crédito de esas funciones; tus tablas del 2b y el 2c arrastran el mismo error.

## Ejercicio 3 — El punto de Lagrange L1 — 15 pts

| Criterio | Máx | Obt. |
| --- | ---: | ---: |
| 3a: `coeficientes_l1(mu)` | 3 | 3 |
| 3a: `distancia_l1(mu)` | 4 | 4 |
| Bloque principal: las cinco raíces, la distancia en km y la comparación con la aproximación de Hill (3b) | 3 | 3 |
| Respuestas a las tres preguntas | 5 | 0 |
| **Subtotal Ejercicio 3** | **15** | **10** |

**Observaciones**
- Tus funciones de L1 pasan las pruebas.
- Imprimes las cinco raíces, la distancia en km y la comparación con Hill.

## Ejercicio 4 — Modos normales de una cadena de masas y resortes — 25 pts

| Criterio | Máx | Obt. |
| --- | ---: | ---: |
| 4a: `polinomio_cadena(N, lam)` con la recurrencia | 3 | 3 |
| 4a: `matriz_cadena(N)` | 2 | 2 |
| 4b: `eigenvalores_cadena(N)` con malla y `ridders`, también con `N` impar | 5 | 0 |
| 4c: `coeficientes_cadena(N)` | 2 | 2 |
| Bloque principal: la comparación con la fórmula exacta y con `metodo_qr` (4b) y la tabla de coeficientes con `horner` (4c) | 5 | 4 |
| Respuestas a las tres preguntas | 8 | 0 |
| **Subtotal Ejercicio 4** | **25** | **11** |

**Observaciones**
- Tu `matriz_cadena` es correcta; la prueba automática falló solo porque tu clase `Matrix` no permite escribir `K[i][j]` (el indexado por renglones que se agregó al `fiscomp` del curso), así que la conté completa.
- Con `N = 9` (impar) tus eigenvalores no coinciden con los exactos: es el caso de `lambda = 2` que el enunciado pedía revisar.

## Calidad — 5 pts

| Criterio | Máx | Obt. |
| --- | ---: | ---: |
| El script corre completo tal como está en tu repositorio | 2 | 2 |
| Código claro, con docstrings en las funciones | 2 | 0.5 |
| Reutilizas lo que ya está en `fiscomp` (sin NumPy ni `math`) | 1 | 1 |
| **Subtotal Calidad** | **5** | **3.5** |

**Observaciones**
- Tus funciones no tienen docstrings.

## Opcional — crédito adicional (hasta 5 pts)

| Criterio | Máx | Obt. |
| --- | ---: | ---: |
| 3c: deducción de la quíntica de Euler | 5 | 0 |
| **Subtotal Opcional** | **5** | **0** |

**Observaciones**
- El 3c era opcional y no lo encontré en tu archivo.

## Penalizaciones (criterios transversales)

| Concepto | Rango | Aplicado |
| --- | --- | ---: |
| Entrega difícil de seguir: varias versiones del archivo y no se distingue cuál es la final | −1 a −2 | 0 |

No descuento por los nombres de tus archivos o carpetas, mientras se entienda dónde está cada cosa y funcione.

**Observaciones**
- No apliqué ninguna penalización.

## Calificación final

| Concepto | Máx | Obtenido |
| --- | ---: | ---: |
| Ejercicio 1 — Oscilador armónico | 30 | 16 |
| Ejercicio 2 — Van der Waals | 25 | 9 |
| Ejercicio 3 — Punto L1 | 15 | 10 |
| Ejercicio 4 — Cadena de masas | 25 | 11 |
| Calidad | 5 | 3.5 |
| Penalizaciones | | 0 |
| Crédito adicional (opcional) | (+5) | 0 |
| **Total** | **100** | **49.5** |

## Comentarios generales y sugerencias

- Tienes buena parte de las funciones hechas.
- Lo que más te costó fue que no respondiste las preguntas y las constantes equivocadas de van der Waals.

## Nota

La suma base es 100 pts; el opcional suma crédito adicional hasta 5 pts. Si algo de esta revisión no te queda claro, coméntamelo.
