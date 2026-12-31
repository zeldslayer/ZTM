# Criterios de aceptación ratificados

Ratificados como especificación. Pendientes de ejecución en CS1. Las referencias M01–M04 remiten al [modelo](modelo.md).


Cada criterio se evalúa por separado. Si falta evidencia para distinguir dos resultados, registrar la limitación. Los enlaces a escenarios indican cobertura parcial.

### F001 · Objetivo de vehículos por línea

**Dado** — Línea operativa en automático. **Acción** — Fijar 12 y verificar otra línea.

**Resultado** — Objetivo manual 12 solo en la elegida. El número activo no cambia por editar el campo.

**Límites y recuperación** — Rechazar valores negativos o no enteros sin alterar el último valor válido. Cero según M01. Cero, fracciones y valores fuera de rango conservan el último objetivo válido.

Escenarios vinculados · V01 V11 | Política relacionada · M01

### F002 · Volver al control presupuestario

**Dado** — Objetivo manual 12 y cálculo nativo 8. **Acción** — Volver a presupuesto.

**Resultado** — El juego vuelve a decidir. Mostrar 8 solo si es observable. Dejar de imponer 12.

**Límites y recuperación** — Al recargar sigue en automático. Un valor recordado no reactiva el modo manual. El límite manual no altera el cálculo nativo.

Escenarios vinculados · V01 | Política relacionada · M01

### F003 · Lista de modelos autorizados por línea

**Dado** — Dos modelos admisibles A y B. **Acción** — Guardar selección y recargar.

**Resultado** — Mantener A y B para nuevas altas sin prometer proporciones. No asignar C por decisión de ZTM.

**Límites y recuperación** — Distinguir automático explícito de lista personalizada agotada. Ver M02. Si A y B faltan, conservar la lista, avisar y esperar cambio explícito o recuperación.

Escenarios vinculados · V01 V04 | Política relacionada · M02

### F004 · Mostrar flota activa

**Dado** — 9 unidades en servicio, 2 en aproximación y 1 en retirada. **Acción** — Abrir y actualizar el panel.

**Resultado** — Mostrar 9 activas. Una unidad en servicio vacía cuenta. Ninguna aparece en dos estados.

**Límites y recuperación** — Ante observaciones contradictorias marcar dato parcial y volver a observar. Separar la retirada de las 9 activas y las 2 en aproximación.

Escenarios vinculados · V01 V11 | Política relacionada · M04

### F005 · Consultar vehículos en cola

**Dado** — Una petición sin vehículo. **Acción** — Observar creación y primera parada.

**Resultado** — La solicitud pasa a aproximación y luego a servicio una sola vez. La cobertura se mantiene.

**Límites y recuperación** — Si no se puede enlazar petición y vehículo, no sumar ambos como confirmados. Con vínculo incierto indicar incertidumbre y no ordenar otra alta.

Escenarios vinculados · V11 | Política relacionada · M04

### F019 · Designar depósito de origen por línea

**Dado** — Dos depósitos válidos A y B. **Acción** — Elegir A y volver después a automático.

**Resultado** — Guardar A solo para la línea elegida y comprobar el origen del siguiente despacho elegible. En automático se libera la preferencia.

**Límites y recuperación** — Si la modalidad no usa depósito, ocultar el control y no registrar un origen ficticio. Tras liberar la preferencia, recuperar A no la reactiva.

Escenarios vinculados · V02 | Política relacionada · M03

### F020 · Comprobar validez del depósito y buscar alternativa

**Dado** — Depósito preferido destruido o incompatible. **Acción** — Comparar con inactividad temporal.

**Resultado** — Nunca enviar a una instalación inválida. Mostrar la causa y si hay alternativa compatible.

**Límites y recuperación** — Sin alternativa, explicar la falta de oferta. No reutilizar la preferencia de un edificio destruido. Un A demolido y reconstruido exige nueva elección.

Escenarios vinculados · V02 | Política relacionada · M03

### F021 · Suspender temporalmente una preferencia por inactividad

**Dado** — A inactivo y B disponible. **Acción** — Observar salida desde B y rehabilitar A.

**Resultado** — A sigue como preferido. Se recupera automáticamente cuando vuelve a ser válido. B figura como origen real.

**Límites y recuperación** — Evitar ciclos de envío y retorno. Alcance de la recuperación según M03. Usar A para la próxima alta elegible y conservar las unidades de B.

Escenarios vinculados · V02 | Política relacionada · M03

### F026 · Excluir modelos ausentes o sin nivel de servicio compatible

**Dado** — Lista A y B. B desaparece. **Acción** — Recargar, recuperar B y repetir.

**Resultado** — A sigue disponible. B queda identificado como ausente y vuelve a evaluarse al regresar.

**Límites y recuperación** — No confundir modelo inexistente con incompatibilidad física. Nunca imponer un modelo inválido. Si tampoco queda A, aplicar la política de lista agotada.

Escenarios vinculados · V05 V11 | Política relacionada · M02

### F027 · Consultar capacidad del modelo seleccionado

**Dado** — Modelo de 80 plazas. **Acción** — Consultar y refrescar tras cambio efectivo a 95.

**Resultado** — Mostrar 95 sin escribir capacidad ni confundir pasajeros con plazas. Con AVO repetir el cambio desde su editor.

**Límites y recuperación** — Sin valor fiable mostrar desconocido. No estimar un total de flota con capacidades incompletas. Repetir sin AVO con un valor observable del juego.

Escenarios vinculados · V03 | Política relacionada · —

### F083 · Persistir datos de línea y reconocer versiones

**Dado** — Configuración propia guardada. **Acción** — Recargar copia y probar formato futuro o incompleto.

**Resultado** — Restituir el formato conocido. No interpretar como antiguo un formato no reconocido. No leer IPT como datos propios.

**Límites y recuperación** — Preservar contenido desconocido sin sobrescribir. Si no puede garantizarse, advertir y detener la escritura de ZTM. Recargar sin reemitir solicitudes ni recuperar observaciones obsoletas.

Escenarios vinculados · V01 V06 | Política relacionada · —

### F086 · Advertir ante gestores incompatibles

**Dado** — Otro gestor de líneas activo. **Acción** — Repetir con orden inverso de carga.

**Resultado** — Identificar el solapamiento e inhibir escrituras de ZTM en conflicto. No retirar parches de terceros.

**Límites y recuperación** — Reevaluar en sesión limpia. VS y AVO por sí solos no son gestores integrales. Verificar que VS o AVO solos no disparan el bloqueo integral.

Escenarios vinculados · V07 | Política relacionada · —

### F096 · Mostrar por qué la flota efectiva no alcanza su objetivo

**Dado** — Objetivo 12, servicio 9, aproximación 2 y solicitud 1. **Acción** — Inspeccionar diagnóstico y cancelar la solicitud.

**Resultado** — Mostrar déficit de servicio 3 y necesidad sin cubrir 0. Al cancelar, la necesidad pasa a 1 si todo lo demás sigue igual.

**Límites y recuperación** — Distinguir causa observada de hipótesis. Si falta visibilidad, aplicar M04. Con S desconocida mostrar 0–1. Con O desconocido omitir ambos cálculos.

Escenarios vinculados · V02 V05 V11 | Política relacionada · M04

### F097 · Distinguir incompatibilidad demostrada y regla externa desconocida

**Dado** — Restricciones verificadas y disjuntas. **Acción** — Retirar la fuente de consulta y volver a evaluar.

**Resultado** — El conflicto confirmado pasa a desconocido si deja de ser verificable. Ausencia de VS significa no aplicable.

**Límites y recuperación** — No simular una lista vacía. Mantener el flujo ordinario sin forzar un modelo. Con VS ausente mostrar no aplicable. Con VS presente e ilegible mostrar desconocido.

Escenarios vinculados · V05 | Política relacionada · M02

### F098 · Conservar excepciones y ajustes ajenos al cambiar complementos

**Dado** — Excepción de VS en A y restricción de AVO aplicable. **Acción** — Comparar A y B con y sin ZTM. Retirar cada complemento en copias.

**Resultado** — Conservar la excepción solo en A y las restricciones en B. No escribir ajustes de terceros ni modificar globalmente el modelo.

**Límites y recuperación** — Sin complementos usar solo datos propios y del juego. El permiso local no anula restricciones técnicas. Sin VS ni AVO conservar selección propia y límites del juego.

Escenarios vinculados · V04 V12 | Política relacionada · M02

### F099 · Liberar estado sin heredarlo al reutilizar identificadores

**Dado** — Línea y depósito con preferencias. **Acción** — Eliminar, recrear con el mismo número y cambiar de ciudad.

**Resultado** — La entidad nueva no recibe datos anteriores. Cambiar solo el nombre de una línea viva preserva su configuración.

**Límites y recuperación** — Si la continuidad de identidad es incierta, aislar la preferencia y solicitar revisión sin reasignarla. Renombrar conserva. Recrear rompe el vínculo. Ante duda aislar.

Escenarios vinculados · V06 | Política relacionada · —
