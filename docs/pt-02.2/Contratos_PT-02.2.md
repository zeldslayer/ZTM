# PT-02.2 · Contratos funcionales de Zeld Transit Manager

WF-PT-0001. Piloto de autobuses urbanos. Especificación ratificada documentalmente en PT-02.2-RAT-CIERRE. P01–P04 ratificadas en PT-02.2-RAT. CT01–CT05 y A01–A46 ratificados por el titular como especificaciones; los 46 casos no se han ejecutado en CS1. Conserva M01–M04, PT-D01–D60, los 16 criterios F ratificados, BL01 e identidad documental Zelds CS1 Mods. No amplía N16 ni decide interfaces del juego.

Los cinco contratos usan entidades del glosario vigente. Cada observación debe identificar ciudad, línea, entidad pertinente, instante o corte coherente, fuente y grado de certeza. Una identidad es estable solo si la continuidad de la entidad está acreditada. El ID numérico, nombre y posición son datos descriptivos por sí solos. Las observaciones no son órdenes persistentes. Cada opción propia queda circunscrita al propietario y ámbito identificados.

## CT01 · Flota y objetivo (F001 F002 F004 F005)

**Entradas y precondiciones.** Línea viva de la ciudad actual, elegible para el piloto, modo presupuestario/manual, valor vigente verificable, objetivo nativo observable cuando proceda, vehículos y solicitudes con identidad y corte. Para modificar, confirmar identidad, capacidad de operación y ausencia de conflicto de escritura. Rango manual positivo por M01; límite superior pendiente de evidencia PT-03. Sin rango verificable, no habilitar el control manual como funcional.

| Estado previo | Evento | Transición y resultado |
|---|---|---|
| Presupuesto | Usuario confirma entero válido O | Manual O para esa línea. No alterar otras líneas ni el recuento instantáneo. |
| Manual O | Nuevo objetivo válido | Sustituir O. No emitir una orden de creación o retirada por mera diferencia. |
| Cualquier modo | Cero, fracción, negativo, desbordamiento, fuera de rango o contexto obsoleto | Rechazar y conservar último modo/valor válido; informar causa. |
| Manual | Usuario confirma presupuesto | Liberar imposición manual, mostrar objetivo nativo solo si observable. El valor manual recordado no tiene efecto. |
| Solicitud vigente S | Vehículo asociado confirmado | Sustituir una solicitud por una unidad en aproximación en el mismo corte. |
| Aproximación P | Primera parada acredita inicio de servicio | Pasar a A con identidad única, incluso si va vacía. |
| P o A | Retirada confirmada | Separar en retirada R. Excluir de cobertura futura; conservar origen si observable. |
| R | Desvinculación confirmada | Excluir de recuentos. |
| S | Cancelación confirmada | Liberar cobertura de esa solicitud. |
| Cualquier estado | Observación duplicada o contradictoria | Fusionar solo evidencia de la misma identidad. Si no puede reconciliarse, marcar parcial/desconocida y reobservar. No contabilizar dos veces. |
| Configuración guardada | Recarga | Restituir solo modo y preferencias verificadas. Reconstruir observaciones. No reemitir peticiones. |

**Invariantes.** Los modos son mutuamente excluyentes. A/P/R no se solapan por vehículo; S cuenta solo solicitudes únicas sin vehículo asociado acreditado. O y los conteos tienen unidad vehículos, salvo S que cuenta solicitudes unitarias; si una petición real representa varias unidades, su cardinalidad debe comprobarse antes de usarla en el cálculo. Una solicitud no observada no prueba cancelación. Una intención no confirmada de retirada no basta para sacar una unidad de A o P. Retirar por exceso de objetivo está fuera de este contrato; no se añade una función de ajuste de pasajeros. El control manual influye en el objetivo por la frontera que PT-03 demuestre, dejando el despacho ordinario al juego.

**Recuperación y aceptación.** Ante dato parcial, conservar último valor configurado válido con etiqueta de antigüedad cuando se muestre; no presentarlo como valor observado actual. Reconstruir y revalidar antes de habilitar una modificación. CT01 no promete acceso a una cola ni modificaciones seguras sin PT-03. Casos A01–A12.

## CT02 · Depósitos (F019 F020 F021)

**Entradas.** Preferencia propia de línea o modo automático; relación verificable línea–depósito–modelo; identidad del edificio, modalidad, estado operativo, restricciones técnicas y externas, existencia de alternativas. Origen efectivo por vehículo, cuando verificable. La preferencia regula incorporaciones futuras; no es un dato de origen.

| Estado previo | Evento | Transición y resultado |
|---|---|---|
| Automático | Elegir depósito A existente, compatible y elegible | Guardar preferencia A para la línea. Verificar el siguiente despacho elegible cuando se observe. |
| Preferido A válido | A inactivo temporalmente | Suspender uso de A, preservar preferencia. Una alternativa B solo si su pareja depósito–modelo es compatible y la frontera de intervención está verificada. |
| A suspendido | A recupera operación y elegibilidad | Volver automáticamente a A en siguientes incorporaciones elegibles. Unidades de B permanecen en servicio y conservan origen real (M03). |
| A preferido | A físicamente incompatible o modalidad cambia | No despachar desde A. Explicar causa y alternativa si existe. Revalidar al cambiar condiciones; no confundir inactividad con demolición. |
| A preferido | Demolición confirmada | Invalidar vínculo; ninguna entidad posterior hereda A por ID reutilizado. Mostrar preferencia invalidada hasta elección expresa o modo automático. |
| A preferido | Identidad/compatibilidad no verificable | Aislar vínculo dudoso; no forzar origen. Distinguir incertidumbre de incompatibilidad observada. |
| Cualquier estado | Usuario elige automático | Liberar preferencia efectiva; recuperación de A no la reactiva. |
| Cualquier estado | Sin alternativa elegible | Exponer falta de oferta demostrada o disponibilidad desconocida. No ordenar despacho adicional ni reintentar ilimitadamente. |
| Modalidad sin depósito | Abrir panel | No mostrar selector de depósito aplicable, no almacenar origen ficticio. Fuera del piloto no habilitar intervención. |

**Política de alternativas.** Si hay varias parejas compatibles y no existe preferencia activa válida, se conserva la decisión ordinaria del juego cuando ello pueda verificarse. Disposición ratificada P02: ZTM no promete ranking, distancia mínima, reparto ni despacho propio durante el piloto. Si el juego no ofrece una frontera que garantice exclusión de candidatos inválidos, declarar la capacidad condicionada y mantener la intervención deshabilitada. No confundir permitir el flujo nativo con certificar que cumple la selección propia.

**Recuperación y aceptación.** Eventos de recuperación no deben sustituir origen de unidades ya activas ni trasladar vehículos. Un origen histórico puede mantenerse si se acredita aunque el edificio ya no exista. No escribir estado de VS ni reconstruir un origen por coincidencia numérica. Casos A13–A21.

## CT03 · Selección de modelos y capacidad (F003 F026 F027)

**Entradas.** Modo automático explícito o selección personalizada propia de una línea; identidades de modelos preferidos; presencia y modalidad/nivel compatibles; capacidad efectiva observable; evaluación competidora por pareja depósito–modelo de CT04. La lista seleccionada contiene preferencias, aunque el modelo no esté disponible actualmente.

| Estado previo | Evento | Transición y resultado |
|---|---|---|
| Automático | Confirmar selección admisible A,B | Guardar lista personalizada para altas futuras. Sin proporciones ni renovación retroactiva. |
| Personalizada A,B | B ausente | Conservar B como ausente, considerar A si resulta elegible. |
| Personalizada | Todos ausentes/inválidos | Estado agotado verificado, conservar lista y avisar. Sin sustitución forzada. |
| Personalizada | Datos incompletos sobre alguna opción | Estado de disponibilidad desconocida; no tratarlo como agotamiento demostrado ni elegir por inferencia. |
| Personalizada agotada | Modelo reaparece y se acredita identidad y compatibilidad | Reevaluar sin nueva selección; no imponer si continúa inválido. |
| Personalizada | Usuario elige automático | Liberar selección activa; el juego decide sin lista impuesta por ZTM. |
| Cualquier modo | Cambio observado de capacidad del modelo | Mostrar capacidad efectiva actual por fuente y corte, incluida modificación legítima por AVO. |
| Cualquier modo | Capacidad ausente, inválida o contradictoria | Mostrar desconocida. No rellenar con valor por defecto ni sumar total incompleto. |

**Invariantes.** Selección de línea y reglas por edificio tienen ámbitos distintos. Una excepción local externa no autoriza un modelo excluido por la lista personalizada. Un modelo ausente difiere de uno incompatible, excluido o desconocido. La capacidad se expresa en plazas/vehículo, no ocupación ni pasajeros transportados. Un ajuste global propio de capacidad está fuera de alcance (D28); no escribir ajustes de AVO, VS ni valores globales de modelos. Repetir con complementos ausentes; no introducir una dependencia obligatoria.

**Recuperación y aceptación.** Conforme a P03, reactivar una preferencia ausente solo si se acredita continuidad del modelo y compatibilidad. Ante identidad dudosa, preservar y aislar la entrada sin reactivarla por parecido nominal. No se define orden, proporciones ni mínimo distinto de la disposición ratificada P01 para una lista confirmada como personalizada. La lista vacía explícita todavía no equivale a automático: se rechaza guardar una selección vacía, conservando la última válida (P01), distinto de una lista antes válida que se agota. Casos A22–A29.

## CT04 · Diagnóstico operativo e interoperabilidad (F096 F097 F098)

**Entradas.** O, A, P y S únicos de CT01 en el mismo corte; modo y preferencias; estado de instalaciones; evaluación técnica/capacidad; fuentes externas VS y AVO disponibles o no. El dato debe ser actual para el corte evaluado. Una hipótesis se etiqueta como tal, sin atribuirla causalmente por correlación.

**Cálculo de diagnóstico.** Déficit de servicio D=max(0,O−A). Necesidad sin cubrir N=max(0,O−A−P−S). O, A, P y S deben ser enteros no negativos verificables; O manual debe además ser positivo y estar dentro de rango. Si S no se puede verificar y O,A,P son completos, N pertenece a [0,max(0,O−A−P)]. Si O o A no se verifican, omitir D y N. Si O y A son completos pero P no, se conserva D y N es desconocida. Si A y P no se pueden separar, no se presentan como exactos. Cuando el intervalo colapsa a [0,0], se muestra necesidad 0 como cota demostrada, manteniendo S como desconocida (P04). No extrapolar frecuencia ni emitir órdenes.

| Ejemplo | O | A | P | S | D | N |
|---|---:|---:|---:|---:|---:|---|
| Solicitud confirmada | 12 | 9 | 2 | 1 | 3 | 0 |
| Materialización | 12 | 9 | 3 | 0 | 3 | 0 |
| Primera parada | 12 | 10 | 2 | 0 | 2 | 0 |
| Cancelación desde ejemplo inicial | 12 | 9 | 2 | 0 | 3 | 1 |
| Solicitudes desconocidas | 12 | 9 | 2 | — | 3 | 0–1 |
| Aproximaciones desconocidas con A acreditada | 12 | 9 | — | 0 | 3 | — |
| Exceso observado | 8 | 9 | 0 | — | 0 | 0 (cota) |
| Objetivo nativo desconocido | — | 9 | 2 | 1 | — | — |

**Evaluación por pareja depósito–modelo.** Aplicar D19 revisada, D30 y D43. Se distinguen imposibilidad técnica, exclusión por lista propia, restricción externa conocida, excepción VS local explícita aplicable, compatibilidad desconocida y complemento ausente (no aplicable). La ausencia de un complemento no es un error. La presencia sin lectura fiable no implica ausencia de restricciones.

| Condiciones observadas | Disposición de ZTM |
|---|---|
| Modalidad o nivel incompatible, edificio inválido, modelo ausente | Nunca forzar la pareja, aun con excepción VS. |
| Lista propia personalizada excluye modelo | No seleccionarlo por decisión de ZTM, aunque VS o AVO permitan. |
| Modelo admitido; VS en depósito A autoriza expresamente una excepción aplicable a restricción global AVO | Respetar la excepción en A si es técnica y efectivamente válida. No generalizar a B. |
| VS en B restringe modelo o AVO lo restringe fuera de excepción aplicable | Respetar restricción efectiva demostrada. |
| Fuente externa presente pero no verificable | Desconocido; no simular lista vacía ni forzar pareja. Conservar ruta ordinaria bajo las restricciones técnicas y propias acreditadas. Si no se puede evitar violar una regla propia, deshabilitar la intervención y explicarlo. |
| Fuente externa ausente | No aplicable; evaluar las restantes fuentes. |
| Todas las combinaciones conocidas disjuntas | Mostrar conflicto demostrado y causa. |
| No hay candidatos confirmados y existe al menos una evaluación desconocida | Compatibilidad no resuelta; no afirmar conflicto global. |

**Separación de cálculo y comandos.** El panel observa y diagnostica. Los cambios de configuración solo proceden de acciones expresas autorizadas y válidas, o de transiciones ratificadas como recuperación de depósito para altas futuras. El control de compatibilidad no retira parches externos ni reescribe listas ajenas. Comparar ZTM solo, con VS, con AVO y ambos. Casos A30–A38.

## CT05 · Persistencia, identidad y conflicto (F083 F086 F099; transversal)

**Entradas.** Preferencias propias, versión de datos, ámbito ciudad/línea, evidencia de continuidad, identidad de depósito y modelo; contexto de mod y fronteras de escritura conocidas. No se fija aún serializador, clave física, formato ni técnica de detección.

| Estado previo | Evento | Transición y resultado |
|---|---|---|
| Datos propios conocidos y entidad continua | Cargar | Restaurar preferencias y modo, revalidar disponibilidad y reconstruir observaciones. |
| Esquema futuro, incompleto o corrupto | Cargar | No interpretar como antiguo ni escribir sobre contenido desconocido. Preservar si es posible; bloquear escrituras afectadas, informar. |
| Datos de otro gestor | Cargar | No importarlos, modificarlos ni atribuirlos a ZTM. |
| Línea viva | Cambiar nombre/número visible sin romper identidad | Mantener preferencias. |
| Línea eliminada o edificio demolido | Reutilización numérica | Invalidar asociación previa; nueva entidad limpia. |
| Identidad dudosa | Cargar/cambiar ciudad o recrear | Aislar datos dudosos, no vincular ni autorizar intervención; pedir revisión. |
| Gestor integral solapado | Detectar conflicto | Inhibir las escrituras en conflicto y mostrar ámbito. Nunca retirar parches ni configuraciones ajenas. |
| Solo AVO/VS | Cargar | No clasificar automáticamente como gestor integral; aplicar CT04. |
| Conflicto resuelto | Reevaluar en sesión limpia | Rehabilitar únicamente tras acreditar condiciones e identidad. |
| Retirada de ZTM o complemento | Cargar en copia | Conservar ciudad cargable según evidencia futura, no tocar claves de terceros. |

**Invariantes.** Persistir preferencias propias y datos mínimos para vínculo seguro. Nada de órdenes de despacho o telemetría persistida como autoridad actual. Una ciudad no hereda datos de otra. Si el mecanismo disponible no permite aislar escrituras, bloquear las de ZTM afectadas y, si no se distingue el ámbito, todas sus escrituras. No intervenir en modos ajenos al piloto. Casos A39–A46.

## Cierre común

Los cuadros expresan condiciones de aceptación, no un diseño de clases, parches o API. La observabilidad, rangos, serialización, orden de carga y rendimiento se verifican en PT-03 antes de diseñar implementación. Pruebas de carga V11 comparan contra control y excluyen barridos globales por petición, reintentos ilimitados y reconstrucción visual por cuadro. No se fija una tolerancia de rendimiento sin mediciones.

Los cálculos numéricos de este documento son comprobables de forma documental. Los 46 casos se mantienen sin ejecutar en CS1. Los escenarios históricos condicionales V08–V10/SVM no se activan. La identidad IV01–IV06 se conserva: etiquetas y unidades, intervalos y datos desconocidos, no color como único significado, tipografía nativa; recursos candidatos privados. Las cinco reservas PT-R01–R05 permanecen abiertas.
