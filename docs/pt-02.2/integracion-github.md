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

## PT-02.2-GH-CIERRE (31 de diciembre de 2026)

La advertencia histórica de Node.js 20 motivó la actualización aislada de checkout a [v7.0.1](https://github.com/actions/checkout/releases/tag/v7.0.1), SHA completo `3d3c42e5aac5ba805825da76410c181273ba90b1`. Su descriptor oficial usa Node.js 24. Se mantuvieron permisos de solo lectura, persist-credentials false, eventos y nombre del check. El único cambio de la rama de prueba docs/pt-02.2-gh-checkout fue el pin. El [run 52910667303](https://github.com/zeldslayer/ZTM/actions/runs/52910667303) y job pqa-doc terminaron satisfactoriamente sin advertencia de obsolescencia de Node.js 20; se revisó el log. La integración documental se condiciona al PASS del HEAD vigente del PR #1.

Se preservan PT22-GH01–PT22-GH08 y las 286 claves C01 privadas, sin nuevas decisiones ni modificación de requisitos. No se modifican rulesets ni accesos; ambas reglas fueron revalidadas. Los tags baseline-* aún no existen; no se verifica su denegación mediante operaciones destructivas. Mantener validación de dependencias y revisión de accesos periódicas. No se autoriza PT-03, fusión, implementación ni pruebas CS1.
