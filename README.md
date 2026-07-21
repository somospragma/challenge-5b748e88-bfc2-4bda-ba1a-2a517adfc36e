# Desarrollo de un sistema de gestión de productos con POO

El sistema de gestión de productos necesita registrar información sobre cada producto. Cada producto tiene un nombre, precio, stock y categoría. El sistema no debe permitir precios negativos ni nombres duplicados. Tu tarea es diseñar y construir este sistema utilizando principios de POO.

## Informacion General

| Campo | Valor |
|-------|-------|
| **Tema** | Implementación de programación orientada a objetos (POO) - intermedio |
| **Nivel** | advanced-l1 |
| **Tipo** | practical |
| **Tiempo estimado** | 3-4 horas |

## Fases del Reto

### Fase 0: Configuración del Proyecto

**Objetivo:** Obtener el proyecto base funcional enviando el Código Base a un asistente de IA, que lo analizará, corregirá errores y generará un ZIP listo para usar.

**Tiempo estimado:** 15-30 minutos

**Instrucciones:**

- Asegúrate de tener instalado para ejecutar el proyecto: Un IDE o editor de código.
- Copia todo el contenido del campo **Código Base** de este reto — incluyendo el texto de instrucciones que aparece al inicio.
- Abre un asistente de IA (Claude en claude.ai, ChatGPT o Gemini — se recomienda Claude), pega el contenido copiado en el chat y envíalo.
- El asistente analizará los archivos, corregirá errores y generará un archivo ZIP descargable. Descárgalo y extráelo en la carpeta donde quieras trabajar.
- Verifica que el proyecto arranca sin errores.

**Entregable:** El proyecto compila/arranca sin errores.

<details>
<summary>Pistas de conocimiento</summary>

- Copia el Código Base completo incluyendo el texto de instrucciones al inicio — esas instrucciones le indican al asistente exactamente qué hacer con los archivos.
- Si el asistente no genera el ZIP automáticamente al terminar el análisis, escríbele: "genera el ZIP ahora".
- Si el proyecto tiene errores al arrancar, comparte el mensaje de error con el mismo asistente para que lo corrija.

</details>

### Fase 1: Diseño de la estructura de datos

**Objetivo:** Definir la estructura de datos para representar un producto y asegurar que se cumplan las reglas de negocio básicas.

**Tiempo estimado:** 1 hora

**Instrucciones:**

- Identifica los atributos necesarios para representar un producto.
- Define las reglas de negocio para validar los atributos del producto.
- Diseña la estructura de datos que cumpla con estas reglas.

**Entregable:** Estructura de datos para un producto con validaciones básicas.

<details>
<summary>Pistas de conocimiento</summary>

- Piensa en cómo representar los datos de manera que sea fácil de mantener y escalar.
- Considera cómo manejarás los errores de validación.

</details>

### Fase 2: Implementación de la lógica de negocio

**Objetivo:** Implementar la lógica de negocio para registrar productos y manejar las validaciones.

**Tiempo estimado:** 1 hora

**Instrucciones:**

- Implementa la lógica para registrar un nuevo producto.
- Asegura que se cumplan las reglas de negocio definidas en la fase anterior.
- Maneja los casos en los que las validaciones fallen.

**Entregable:** Lógica de negocio para registrar productos con manejo de validaciones.

<details>
<summary>Pistas de conocimiento</summary>

- Piensa en cómo estructurar tu código para que sea fácil de leer y mantener.
- Considera cómo manejarás los casos de error.

</details>

### Fase 3: Optimización y refactoring

**Objetivo:** Optimizar y refactorizar el código para mejorar su eficiencia y mantenibilidad.

**Tiempo estimado:** 1 hora

**Instrucciones:**

- Analiza el código implementado en las fases anteriores.
- Identifica áreas de mejora en términos de eficiencia y mantenibilidad.
- Refactoriza el código para aplicar las mejoras identificadas.

**Entregable:** Código refactorizado y optimizado para registrar productos.

<details>
<summary>Pistas de conocimiento</summary>

- Piensa en cómo puedes mejorar la eficiencia del código sin sacrificar la legibilidad.
- Considera patrones de diseño que puedan aplicarse para mejorar la mantenibilidad.

</details>

## Dimensiones Evaluadas

- **queEs**: ¿Qué es un producto en el contexto de este sistema?
- **paraQueSirve**: ¿Para qué sirven las validaciones en el registro de productos?
- **comoSeUsa**: ¿Cómo se usa la estructura de datos para representar un producto?
- **erroresComunes**: ¿Qué errores comunes pueden ocurrir al registrar un producto y cómo los manejarías?
- **queDecisionesImplica**: ¿Qué decisiones de diseño tomaste al refactorizar el código?

## Criterios de Evaluacion

- Definición de la estructura de datos para un producto.
- Implementación de la lógica de negocio para registrar productos.
- Manejo de errores de validación.
- Refactorización y optimización del código.

---

*Reto generado automaticamente por Challenge Generator - Pragma*
