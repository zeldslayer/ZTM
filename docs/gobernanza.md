# Gobernanza de ZTM

PT-02.1-RAT-CIERRE · 30 de diciembre de 2026

| ID | Disposición |
|---|---|
| GH01 | MIT para el código y documentación propios de ZTM. No concede derechos sobre DLL, recursos ni código ajenos. |
| GH02 | Mantener el repositorio público. |
| GH03 | Escritura y administración por el titular zeldslayer mediante su cuenta y la integración autorizada ChatGPT Codex Connector. No invitar colaboradores, añadir claves de despliegue ni autorizar otras aplicaciones sin decisión del titular. |
| GH04 | Limitar interacciones a colaboradores durante seis meses por período. Renovar antes de vencer. |
| GH05 | Mantener main protegido y trabajar en ramas por etapa. Integración mediante PR autorizado. |

## Flujo Git

- main conserva los cortes aprobados. Ramas docs/ para documentación, feature/ para desarrollo autorizado y fix/ para correcciones. Nombrar la etapa en cada PR.
- La regla activa de main exige PR, impide eliminación y force push, y no tiene excepciones. Exige cero aprobaciones de otras cuentas para evitar bloquear al único titular. Las comprobaciones documentales y la aprobación del titular se registran antes de integrar.
- No imponer pruebas de juego ni CI inexistentes. Añadir comprobaciones obligatorias cuando existan y se validen. Conservar BL01 y conciliar C01 en el registro privado.
- Los PR públicos de terceros están restringidos por el límite temporal. El permiso de lectura, copia y fork permanece. No aceptar aportes externos ni fusionar PR automáticamente.
- Las cinco reservas de terceros se mantienen abiertas. La licencia del material propio no las resuelve.

No iniciar PT-02.2 ni fusionar el PR #1 en este corte.
