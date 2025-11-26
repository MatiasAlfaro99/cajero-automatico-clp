# Simulador de Cajero Automático Chileno (CLP)

Este proyecto implementa un sistema de dispensación de efectivo diseñado específicamente para el sistema monetario chileno (CLP). Se enfoca en resolver el **Problema de Cambio de Monedas** utilizando un **Algoritmo Codicioso (Greedy Algorithm)** bajo restricciones de inventario finito.

La solución fue construida utilizando **Python 3 puro** (sin frameworks externos) y siguiendo estrictamente metodologías de **Desarrollo Guiado por Pruebas (TDD)**.

## Implementación Algorítmica

La lógica central reside en la clase `CajeroAutomatico`. La solución aborda dos restricciones técnicas principales:
1.  **Optimización:** Minimizar la cantidad total de billetes entregados al usuario.
2.  **Gestión de Inventario:** Adaptar la distribución de billetes basándose en el stock físico disponible en el momento.

### Descripción Lógica
El algoritmo itera a través de las denominaciones ordenadas de manera descendente ($D = \{20000, 10000, 5000, 2000, 1000, 500\}$). Para cada denominación $d \in D$, el algoritmo calcula la cantidad $q$ a dispensar usando la siguiente lógica matemática:

$$q = \min \left( \left\lfloor \frac{\text{Monto Restante}}{d} \right\rfloor, \text{Stock Disponible}_d \right)$$

Esto asegura que nunca intentemos entregar más billetes de los que existen físicamente en el cajero.

### Integridad de Transacción (Atomicidad)
Para asegurar la consistencia de los datos financieros, el sistema implementa una **estrategia de confirmación en dos fases**:
1.  **Fase de Validación:** Se realiza una simulación en memoria para verificar si el monto solicitado puede ser cubierto completamente con el inventario actual sin dejar residuo.
2.  **Fase de Commit:** Solo si la validación es exitosa, la transacción se finaliza y se actualiza el estado del stock interno (`self.__stock`).

## Estrategia de Testing (TDD)

El desarrollo siguió un ciclo estricto de TDD (Rojo-Verde-Refactorizar). La suite de pruebas (`test_cajero.py`) cubre el 100% de la lógica de negocio crítica utilizando el framework nativo `unittest`.

**Escenarios de Prueba Clave:**
* **Distribución Óptima:** Verifica que el algoritmo priorice las denominaciones más altas (ej: $20.000).
* **Restricciones de Stock Finito:** Simula escenarios de escasez donde los billetes de alto valor se agotan, forzando al algoritmo a recalcular usando denominaciones menores.
* **Indivisibilidad:** Asegura que el sistema rechace montos que no pueden formarse con las denominaciones disponibles (ej: solicitar $17.600 cuando la unidad mínima es $500).
* **Encapsulamiento:** Verifica que los atributos sensibles (saldo total, conteo de billetes) estén protegidos del acceso externo directo.

## Estructura del Proyecto

.
├── cajero.py        # Lógica de Dominio (Modelo)
├── interfaz.py      # Capa de Presentación (Vista/Controlador Tkinter)
├── test_cajero.py   # Suite de Pruebas Unitarias
├── main.py          # Punto de entrada CLI (Consola)
└── README.md        # Documentación Técnica
