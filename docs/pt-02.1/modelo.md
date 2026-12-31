# Zeld Transit Manager · PT-02.1-RAT

**WF-PT-0001 · Autobuses urbanos · 30 de diciembre de 2026**

M01–M04 quedan ratificadas. Los 16 criterios se mantienen formalizados y pendientes de ratificación específica. La aceptación funcional en CS1 sigue sin ejecutar.

## Políticas del piloto

**M01 · Objetivo cero**. Reservar cero para una futura pausa explícita. En el piloto admitir enteros positivos dentro del rango verificado.

**M02 · Ningún modelo seleccionado disponible**. Conservar la lista, avisar y no forzar sustituciones. Permitir al jugador pasar expresamente a automático.

**M03 · Depósito recuperado**. Aplicar el retorno a nuevas incorporaciones. Mantener en servicio los vehículos de la alternativa.

**M04 · Solicitudes sin visibilidad fiable**. Mostrar la necesidad como intervalo o desconocida. Dejar el despacho ordinario al juego sin emitir peticiones adicionales por inferencia.

## Qué debe explicar el panel

Una línea tiene un objetivo de **12** autobuses. Nueve están en servicio, dos van hacia su primera parada y hay una solicitud confirmada sin vehículo. Faltan **3 en servicio**. Las tres incorporaciones ya están cubiertas. Pedir otra unidad duplicaría parte de la demanda.

| Momento | Servicio | Aproximación | Solicitudes | Déficit de servicio | Necesidad sin cubrir |
|---|---:|---:|---:|---:|---:|
| Observación inicial | 9 | 2 | 1 | 3 | 0 |
| Se crea la unidad solicitada | 9 | 3 | 0 | 3 | 0 |
| Primera parada de esa unidad | 10 | 2 | 0 | 2 | 0 |
| Alternativa desde el inicio, solicitud cancelada | 9 | 2 | 0 | 3 | 1 |
| Solicitudes desconocidas, demás datos completos | 9 | 2 | Desconocidas | 3 | 0–1 |

La necesidad es una estimación para diagnóstico. No concede autorización para crear vehículos. Las esperas entre solicitudes no acreditan una frecuencia real de paso.

## Entidades y estados

Una ciudad contiene líneas. Cada línea tiene modo de control, selección de modelos y preferencia de depósito. Cada solicitud pertenece a una línea. Al materializarse deja de contar como solicitud y da paso a una unidad en aproximación. Cada vehículo tiene un modelo y, si se observa, un depósito de origen. El origen histórico y la preferencia actual pueden diferir.

| Estado de origen | Evento observado | Resultado |
|---|---|---|
| Solicitud vigente | Cancelación confirmada | Liberar su parte de demanda. |
| Solicitud vigente | Se identifica el vehículo asociado | Descontar la petición y contar el vehículo en el mismo corte. |
| Aproximación | Inicio de servicio en la primera parada | Contar como activo, aunque esté vacío. |
| Aproximación o servicio | Retirada confirmada | Excluir de la cobertura futura y mostrar por separado. |
| Retirada | Desvinculación | Dejar de contar. |
| Cualquier estado | Datos contradictorios o identidad dudosa | Marcar incertidumbre. No inferir cancelación por un dato ausente. |

Con objetivo O, activos A, aproximaciones P y solicitudes vigentes únicas S, el déficit de servicio es **máx(0, O − A)** y la necesidad sin cubrir es **máx(0, O − A − P − S)**. Para S desconocida y el resto completo, el intervalo va de 0 a máx(0, O − A − P). Si tampoco se conoce O o no se pueden separar A y P, omitir el cálculo afectado. El exceso sobre el objetivo no dispone una retirada automática. Las reglas se aplican por línea y en el mismo instante de observación.

## Precedencia funcional

1. Comprobar ciudad, identidad, línea vigente y ausencia de un gestor integral en conflicto. Inhibir solo las intervenciones en conflicto. No tocar configuraciones ajenas.
2. Distinguir objetivo manual de cálculo presupuestario. Separar el objetivo de la disponibilidad de modelos. Si es automático, no mantener una segunda orden manual activa.
3. Descartar opciones imposibles por modalidad, modelo ausente o instalación inválida. Una excepción comercial o de configuración no resuelve imposibilidad técnica.
4. Evaluar la pareja depósito y modelo. Una excepción explícita de Vehicle Selector (VS) puede prevalecer en ese edificio sobre una restricción global de Advanced Vehicle Options (AVO) donde se aplique. Sigue siendo necesaria la admisión del modelo por la línea. Evitar la intersección indiscriminada de tres listas.
5. Si la regla externa no es observable, conservar la ruta ordinaria y mostrar incertidumbre. Si las reglas son conocidas y disjuntas, explicar el conflicto y ofrecer revisión. No asumir acceso a métodos internos.
6. Si el depósito está temporalmente inactivo, conservar su preferencia y permitir alternativa compatible. Recuperarlo automáticamente al reactivarse conforme a D56–D57. Si fue demolido, invalidar el vínculo. Nunca vincular por coincidencia numérica.

## Operación sin dependencias obligatorias

| Entorno | Comprobación |
|---|---|
| ZTM solo | Configurar la línea y recargar con valores propios y del juego. Reglas de complementos ausentes no aplicables. |
| ZTM y VS | Respetar selección por edificio. Sin acceso a sus listas, no afirmar que están vacías. |
| ZTM y AVO | Refrescar la capacidad efectiva sin editarla. No atribuir a AVO una restricción que no se observa. |
| Los tres | Comparar con VS y AVO solos, incluida una excepción local. Distinguir cambios de línea de cambios externos. |

Guardar solo preferencias propias, su versión y los datos necesarios para vincularlas con seguridad. Reconstruir observaciones al cargar. No restaurar solicitudes como órdenes nuevas. Validar por separado la posibilidad real de observar peticiones y conservar datos de un esquema posterior.
