# PT-02.1-IV · Identidad visual de Zeld Transit Manager

Adopción documental solicitada por el titular antes de PT-02.2. Origen Zelds CS1 Mods 1.0, TM-01.3-CIERRE / WF-TMPE2-0001. Se mantiene WF-PT-0001, Zeld Transit Manager y ZTM. El alcance funcional del piloto continúa siendo autobuses urbanos.

## Disposiciones locales

| ID | Disposición | Estado |
|---|---|---|
| ZTM-IV01 | Adoptar la identidad común 07A para fondo oscuro y B1 para fondo claro. Usar los valores de marca sin variaciones por mod. | Adoptada documentalmente |
| ZTM-IV02 | Conservar la firma familiar y el nombre propio Zeld Transit Manager (ZTM). Mantener las cuatro variantes del pictograma ZTM suministrado como candidatas. | Símbolo pendiente de ratificación local |
| ZTM-IV03 | Adoptar la jerarquía tipográfica documental común. En CS1 mantener fuentes nativas hasta comprobar la compatibilidad. | Adoptada documentalmente |
| ZTM-IV04 | Aplicar la gramática común a la descripción de datos de flota y diagnóstico. Guardar las propuestas de roles UI, microiconos, mapa y opacidad como referencia. | Descripción adoptada, UI pendiente |
| ZTM-IV05 | Preservar el comportamiento y las dependencias del juego. No incorporar un motor visual compartido, atlas, parches ni fuentes durante esta etapa. | Límite vigente |
| ZTM-IV06 | Verificar procedencia, licencias y validación nativa de cada recurso antes de integrarlo en el mod o distribuirlo. | Reserva de publicación y ejecución |

## Paleta documental

| Función | 07A | B1 |
|---|---|---|
| Fondo | #0C2746 | #F2F7FC |
| Texto | #FFFFFF | #0C2746 |
| Texto secundario | #B8D8F4 | #0B315A |
| Acento | #E5A93C | #1F5D99 |

Escala nominal de retícula 4 y controles principales de 40 unidades lógicas según el sistema común. Las medidas de referencia no son valores de textScale de Unity. Los roles cromáticos específicos, dimensiones de ventana y estados de interacción quedan condicionados por las decisiones de UI y la prueba en CS1.

## Tipografía

| Uso | Familia | Peso documental |
|---|---|---|
| Marca familiar | Overpass | 800 |
| Nombre del producto | Barlow Condensed | 700 |
| Texto principal | Source Sans 3 | 400, 600 |
| Texto secundario | Overpass | 400, 600 |
| Datos y códigos | Overpass Mono | 400, 600 |
| Alternativa monoespaciada | Iosevka Normal | 400 |

Los pesos de texto son recomendaciones. No se incluyen binarios tipográficos. Los avisos OFL del kit se conservan para comprobar las muestras. La identidad documental no modifica los nombres técnicos, controles ni la compatibilidad funcional de ZTM.

## Símbolo de producto

Las variantes ZTM-07A, ZTM-B1, ZTM-blanco y ZTM-negro del kit son candidatos de identidad de producto. Se conservan sus SVG normales y micro y los PNG originales. El motivo representa un vehículo de transporte frontal con un elemento superior que recuerda al transporte guiado. Es coherente como candidato para una futura gestión multimodal, aunque puede sugerir tranvías o trenes mientras el piloto está centrado en autobuses. No se ratifica el pictograma por esta observación. No se estira, recolorea ni usa el símbolo de TM:PE2 como sustituto. Se solicita una elección local cuando se revise la marca de producto.

## Aplicación a ZTM

Una ficha de flota de referencia puede presentar el siguiente ejemplo sintético, basado en M01–M04. No representa datos del juego.

| Indicador | Valor | Unidad | Estado o contexto |
|---|---:|---|---|
| Objetivo | 12 | vehículos | Manual |
| En servicio | 9 | vehículos | Activo |
| En aproximación | 2 | vehículos | Confirmado |
| Solicitudes | — | solicitudes | Sin datos fiables |
| Déficit de servicio | 3 | vehículos | Derivado de objetivo y servicio |
| Necesidad sin cubrir | 0–1 | vehículos | Intervalo por solicitudes desconocidas |
| Depósito preferido | A | — | Inactivo temporalmente |
| Depósito efectivo | B | — | Origen observado de la unidad |

Cero, ausencia, incompatibilidad, incertidumbre y no aplicable deben ser distinguibles por texto o forma además del color. La ficha muestra, pero no emite comandos. Una excepción local y una incompatibilidad técnica necesitan significados separados conforme a D19 revisada y F097–F098. El diagnóstico no autoriza solicitudes adicionales ni cambios de modelo.

## Límites de adaptación

Nivel A (identidad y datos externos) adoptado. Niveles B y C (descripción nativa y estilo parcial reversible) quedan como candidatos sujetos a validación. Nivel D sigue aplazado. UI-D04, UI-D05, UI-D08 y UI-D09 continúan aplazadas. UI-D06 preserva interacción existente, UI-D07 exige pictogramas propios con legibilidad nativa por comprobar, UI-D10 impide dependencia binaria común inicial.

El fichero de mapeo UI-AT01–UI-AT18 corresponde al plan de pruebas futuras de ZTM. Todos quedan sin ejecutar. El criterio UI-AT06 se adapta a las transiciones de línea, objetivo, depósito y modelo del proyecto; no se importan las funciones de tráfico de TM:PE2. UI-AT16 remite a los contratos y a las reservas de ZTM, sin heredar CT/CS de otros mods.

La aplicación en el juego y la publicación de activos gráficos requieren validar su alcance y procedencia. Las cinco reservas de PT-00 se mantienen abiertas. La licencia MIT del proyecto no se extiende automáticamente a los recursos de terceros. No se inicia PT-02.2.

Consulta también [la matriz de adecuación](adecuacion-visual.tsv) y [el plan de validación visual](validacion-visual.tsv).
