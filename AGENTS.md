# Zeld Transit Manager

- Escribe la documentación en español. Mantén el código documental PT y el flujo WF-PT-0001.
- Antes de modificar requisitos, identifica el último corte aprobado. Si falta, pide el documento necesario. Conserva BL01 inmutable y concilia C01 con cada cambio.
- Limita el piloto a autobuses urbanos. Distingue preferencias persistentes de observaciones de la simulación. Nunca deduzcas una orden de despacho de un déficit mostrado.
- Verifica la entrada y la salida recuperada con PQA-01. Informa por separado de pruebas documentales y pruebas en el juego.
- Mantén fuera del árbol público DLL del juego, recursos o código ajenos sin autorización, partidas, credenciales y archivos privados de trabajo.
- El alcance actual es documental. La implementación, las pruebas en CS1 y la distribución requieren una etapa posterior autorizada.

## Referencias de trabajo

Consulta [el modelo](docs/pt-02.1/modelo.md) y [los criterios ratificados](docs/pt-02.1/aceptacion.md) antes de editar. La agenda de PT-02.2 describe trabajo futuro. Si una modificación afecta a BL01 o C01, contrástala con el corte privado vigente y registra en el PR los identificadores afectados. No adjuntes el archivo privado al PR.

- Trabaja en ramas por etapa (docs/, feature/, fix/). Integra en main exclusivamente mediante PR autorizado. No fusiones automáticamente. Conserva la licencia MIT para material propio y las reservas sobre terceros.

- Para documentación visual, aplicar [la identidad común](docs/identidad-visual.md). Preservar los tokens originales y las fuentes nativas de CS1 hasta validación. No publicar los recursos candidatos ni incorporar dependencias de diseño antes de verificar sus permisos y su aprobación.

- Consultar los [contratos PT-02.2 ratificados](docs/pt-02.2/Contratos_PT-02.2.md); preservar P01–P04, CT01–CT05 y A01–A46 ratificados; los casos permanecen sin ejecutar en CS1 y E01–E11 pendientes de PT-03. No convertir la especificación en código ni fijar APIs sin PT-03.

Para reanudar trabajo, consulta [STATE.md](STATE.md) en el SHA del último corte privado antes de editar.

- Aplicar [la integración GitHub](docs/pt-02.2/integracion-github.md): comprobar SHA esperado, no forzar referencias, ejecutar PQA-doc y mantener C01 privado. Los checks públicos no acreditan CS1.
