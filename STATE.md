# ZTM · Estado de continuidad

- Proyecto: Zeld Transit Manager (WF-PT-0001); CS1, piloto autobuses urbanos.
- Etapa: PT-02.2-GH-CIERRE, cierre documental de integración GitHub sujeto a PQA-doc del HEAD del PR. PT-03 aún no autorizado.
- Rama de trabajo: `docs/pt-02.1-rat`; PR #1 abierto; no fusionar sin autorización expresa.
- Base: BL01 inmutable; C01 privado, 286 claves (278 previas intactas y 8 disposiciones PT22-GH nuevas). Conservar 60 decisiones, 101 capacidades, 16 F, 12 V, cinco reservas y 18 pruebas visuales pendientes.
- Ratificado: M01–M04, 16 criterios F, P01–P04, CT01–CT05 y A01–A46. Los 46 casos siguen sin ejecutar.
- Pendiente: E01–E11, validación CS1, símbolo e identidad nativa. No implementación ni distribución.

- Integración GitHub: [PT22-GH01–PT22-GH08](docs/pt-02.2/integracion-github.md). PQA-doc probado en rama aislada con checkout v7.0.1 fijado a SHA y Node.js 24; check obligatorio en main y ruleset baseline-* activos. Verificar estado real antes de integrar. No crear tags hasta nueva autorización.

## Recuperación
1. Consulta AGENTS.md y este archivo en el SHA exacto del PR indicado en el último checkpoint privado.
2. Recupera el checkpoint privado vigente; verifica SHA-256 del ZIP y MANIFEST.sha256. Ejecuta el cotejo documental PQA-01 de entrada y concilia C01.
3. Lee solo los documentos que correspondan a los identificadores de la etapa autorizada.
4. Si hay discrepancia de SHA, estados, reservas o alcance, detente y concilia. No deduzcas autorizaciones de un resumen.
5. Al finalizar una etapa, registra el delta C01, PQA-01 de salida, actualiza este índice y fija el nuevo SHA en el handoff privado.

Referencias: [AGENTS.md](AGENTS.md), [contratos](docs/pt-02.2/README.md), [criterios](docs/pt-02.1/aceptacion.md), [gobernanza](docs/gobernanza.md).

El registro privado C01, los documentos versionados y las ratificaciones explícitas constituyen la evidencia; este índice no los sustituye.
