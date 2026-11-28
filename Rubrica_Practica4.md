# Rúbrica — Práctica 4 (Matrices triangulares, sistemas lineales con objetos y complejidad)

- **Alumno:** Angel Damián Martínez Vera
- **Repositorio:** Practica1-Fisica_Computacional
- **Fecha de revisión:** 23 de noviembre de 2026

Revisión de la Práctica 4

## Resultado de las pruebas automáticas

Corrí `pruebas_practica_04.py` con tu código acomodado en la estructura del repositorio del curso (tu `matrices.py`, tu `algebra_lineal.py` y tu `complejidad.py`, estén donde estén en tu repositorio). La tabla resume cuántas pruebas pasaron en cada grupo; en "Detalle" anoto qué falló.

| Grupo de pruebas | Ejercicio | Pasaron | Detalle |
| --- | --- | --- | --- |
| `TestMatricesTriangulares` | 1 | 8/8 |  |
| `TestSistemaTriangular` | 2 | 10/11 | Fallaron: `flops`. |
| `TestComplejidad` | 3 | 3/3 |  |
| `TestEliminacionGaussiana` | 4a | 8/9 | Fallaron: singular (la eliminación termina). |
| `TestSistemaLineal` | 4b | 7/8 | Fallaron: matriz singular. |
| `TestFactorizacionLU` | 4c y 4d | 6/8 | Fallaron: determinante, matriz singular. |

## Ejercicio 1 — Clases hijas de `Matrix`: matrices triangulares — 20 pts

| Criterio | Máx | Obt. |
| --- | ---: | ---: |
| Heredan de `Matrix`, llaman a `super().__init__` y rechazan matrices no cuadradas o con elementos del lado equivocado | 6 | 6 |
| `diagonal()`, `determinant()` e `is_singular()` correctos | 5 | 5 |
| `transpose()` regresa la triangular del otro tipo | 4 | 4 |
| Los mensajes de error dicen qué está mal (y en qué posición) | 2 | 2 |
| Docstrings en las clases y los métodos (`Parameters`, `Returns`, `Raises`) | 3 | 2.5 |
| **Subtotal Ejercicio 1** | **20** | **19.5** |

**Observaciones**
- Tus `LowerTriangularMatrix` y `UpperTriangularMatrix` hacen todo lo que se pedía; con `[[2, 0, 0], [1, 3, 0], [4, 5, 6]]` me dio determinante 36 y la transpuesta sale superior.

## Ejercicio 2 — La clase `SistemaTriangular` — 25 pts

| Criterio | Máx | Obt. |
| --- | ---: | ---: |
| Resuelve sistemas inferiores y superiores (`resolver`, cada sustitución y `residuo`) sin modificar la lista `b` | 8 | 8 |
| `TypeError` y `ValueError` en los casos que pide el enunciado | 4 | 4 |
| `MatrizSingularError` (hija de `ValueError`): atrapas el `ZeroDivisionError` donde se divide y la encadenas con `from`, diciendo en qué renglón está el cero | 5 | 5 |
| `flops` vale exactamente `n^2` y se reinicia en cada resolución | 4 | 0 |
| Docstrings de la clase y de los métodos, con todas las excepciones en `Raises` | 4 | 0.5 |
| **Subtotal Ejercicio 2** | **25** | **17.5** |

**Observaciones**
- Atrapas el `ZeroDivisionError` donde se divide y lo encadenas con `from`, con un mensaje que dice en qué renglón está el cero.
- Tu conteo no da `n^2` (para `n = 10` da 65): no cuentas todas las multiplicaciones y restas de cada renglón.
- Tus métodos de `SistemaTriangular` no tienen docstrings.

## Ejercicio 3 — Complejidad: contar y medir — 25 pts

| Criterio | Máx | Obt. |
| --- | ---: | ---: |
| El script corre tal como está en tu repositorio y guarda los datos en `datos/` junto al script | 3 | 3 |
| 3a: conteo a mano exacto del producto punto (`2n - 1`) y del producto de matrices (`2n^3 - n^2`), con su orden | 4 | 4 |
| 3b: funciones "contando" y `datos/conteo_flops.dat` con los cuatro conteos exactos, encabezado `#` y cinco columnas | 6 | 5 |
| 3c: `datos/tiempos.dat` con `n` duplicándose, tres columnas, y el exponente `p` calculado con código | 6 | 6 |
| 3d: respuestas a las tres preguntas | 6 | 5 |
| **Subtotal Ejercicio 3** | **25** | **23** |

**Observaciones**
- Mediste bien los tiempos y calculaste bien `p`.
- Para la columna de sustitución no usaste el atributo `flops` de `SistemaTriangular`, sino otra cuenta; por eso tu archivo sí coincide con `n^2` aunque tu clase no.
- Tus respuestas del 3d son correctas pero breves: no dices qué valores de `p` obtuviste.

## Ejercicio 4 — Sistemas lineales con objetos: eliminación gaussiana y LU — 25 pts

| Criterio | Máx | Obt. |
| --- | ---: | ---: |
| 4a: `EliminacionGaussiana` deja `U`, `b_nuevo` y `L` correctos (también con ceros de redondeo), no modifica `A` ni `b`, y levanta `TypeError`, `ValueError` y `PivoteCeroError` | 9 | 8 |
| 4b: `SistemaLineal` resuelve con `resolver_gauss()`, calcula el residuo y valida sus entradas | 5 | 4.5 |
| 4c y 4d: `FactorizacionLU` (`L U = A`, varios `b` con la misma factorización, `resolver_lu`, determinante e inversa) | 6 | 5 |
| Diseño: cada pieza usa las anteriores (una sola eliminación, una sola sustitución) en lugar de repetir sus ciclos | 5 | 5 |
| **Subtotal Ejercicio 4** | **25** | **22.5** |

**Observaciones**
- Respetaste la idea del ejercicio: nada de ciclos repetidos, cada clase se apoya en las anteriores.
- Con una matriz singular como `[[1, 2], [2, 4]]` tu eliminación levanta `PivoteCeroError` al llegar al último renglón, donde ya no se divide entre el pivote; ahí la eliminación debía terminar y dejar que la sustitución levantara `MatrizSingularError`.

## Calidad — 5 pts

| Criterio | Máx | Obt. |
| --- | ---: | ---: |
| Código claro y documentado en el Ejercicio 4, una sola versión de cada archivo y se distingue cuál es la final | 5 | 3 |
| **Subtotal Calidad** | **5** | **3** |

**Observaciones**
- A tus `SistemaLineal` y `FactorizacionLU` les falta la descripción de la clase.

## Opcionales — crédito adicional (hasta 5 pts)

| Criterio | Máx | Obt. |
| --- | ---: | ---: |
| 4e: `EliminacionConPivoteo`, que resuelve la matriz con pivote cero | 3 | 0 |
| 3e: gráfica log-log de los tiempos, subida al repositorio | 2 | 0 |
| **Subtotal Opcionales** | **5** | **0** |

**Observaciones**
- No entregaste los opcionales.

## Penalizaciones (criterios transversales)

| Concepto | Rango | Aplicado |
| --- | --- | ---: |
| Entrega difícil de seguir: varias versiones de un archivo y no se distingue cuál es la final | −1 a −2 | 0 |

No descuento por los nombres de tus archivos, clases o carpetas, mientras se entienda dónde está cada cosa y funcione.

**Observaciones**
- No te apliqué penalizaciones.

## Calificación final

| Concepto | Máx | Obtenido |
| --- | ---: | ---: |
| Ejercicio 1 — Matrices triangulares | 20 | 19.5 |
| Ejercicio 2 — `SistemaTriangular` | 25 | 17.5 |
| Ejercicio 3 — Complejidad | 25 | 23 |
| Ejercicio 4 — Gauss y LU con objetos | 25 | 22.5 |
| Calidad | 5 | 3 |
| Penalizaciones | | 0 |
| Crédito adicional (opcionales) | (+5) | 0 |
| **Total** | **100** | **85.5** |

## Comentarios generales y sugerencias

- La mayor parte de tu código funciona.
- Lo que te costó puntos fueron el conteo de flops, el caso de la matriz singular en la eliminación y los docstrings de `SistemaTriangular`.

## Nota

La suma base es 100 pts; los opcionales suman crédito adicional hasta 5 pts. Si algo de esta revisión no te queda claro, coméntamelo.
