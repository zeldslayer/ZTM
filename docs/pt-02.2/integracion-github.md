# PT-02.2-GH-RAT-EXEC — Integración GitHub

El titular autorizó la ratificación y ejecución progresiva de las ocho disposiciones GH01–GH08 de PT-02.2-GH. Para evitar colisiones con GH01–GH05 de la gobernanza de PT-02.1, se usan los identificadores PT22-GH01–PT22-GH08. Los identificadores originales y sus significados permanecen intactos.

| ID | Disposición ratificada | Condición operativa |
|---|---|---|
| PT22-GH01 | Auditar periódicamente rulesets y permisos | Cotejar configuración, no presumir acceso |
| PT22-GH02 | PQA-doc público y sin secretos | Prueba local (1 positiva, 6 negativas) y ejecución remota aislada satisfactoria |
| PT22-GH03 | Requerir pqa-doc sobre main | Check real en PR verificado, pqa-doc obligatorio en Protect main, productor GitHub Actions; sin bypass |
| PT22-GH04 | Ruleset para tags baseline-* | Bloquear actualizaciones y eliminaciones sin bypass, no restringir creación; regla Protect baseline tags activa y verificada; 0 etiquetas coincidentes. No se crean tags |
| PT22-GH05 | Actualizar STATE.md por corte aprobado | Mantener como índice, no sustituye C01 privado |
| PT22-GH06 | Escrituras fast-forward con SHA esperado | Detener ante discrepancia; no force push |
| PT22-GH07 | Revisar accesos e interacciones externas | Mantener política de titular, conector y restricciones temporales |
| PT22-GH08 | Recuperación selectiva por claves C01 y SHA | Verificar ZIP, manifiesto y BL01 en privado, cargar solo documentos necesarios |

PQA-doc valida estructura, trazabilidad y estados de documentación pública. El workflow se probó en la rama docs/pt-02.2-gh-pqa (run [52909206832](https://github.com/zeldslayer/ZTM/actions/runs/52909206832), job pqa-doc), con advertencia no bloqueante por Node.js 20 de checkout ejecutado en Node.js 24. No constituye verificación de C01 privado ni pruebas en CS1. No escanea secretos exhaustivamente. Los estados y conjuntos congelados se actualizan solo mediante etapa ratificada.

Se verificaron por relectura [Protect main](https://github.com/zeldslayer/ZTM/settings/rules/30948443) y [Protect baseline tags](https://github.com/zeldslayer/ZTM/settings/rules/30955668), ambos activos y sin bypass. La configuración efectiva deberá volver a comprobarse en cada corte. No se autoriza fusión del PR #1, inicio de PT-03 ni implementación.
