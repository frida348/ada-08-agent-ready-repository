# Repository readiness audit

## BEFORE

Referencia: ada08-baseline. Puntos = peso × nota / 5.

| Dimensión | Peso | Nota | Puntos | Evidencia y brecha |
|---|---:|---:|---:|---|
| Navegación |15|3|9|README explica el ejemplo y las pruebas. Falta un mapa.|
| Instrucciones |15|0|0|Ausencia de AGENTS.md.|
| Build/run/test |15|3|9|README incluye unittest. Falta un comando integral.|
| Arquitectura |10|1|2|Una función pública en src, límites implícitos.|
| Trazabilidad |10|4|8|CR-02 referencia CS-01 y CS-02.|
| Automatización |10|1|2|Existe una prueba, sin gate común.|
| Pruebas/evidencia |15|3|9|Unittest comprueba la búsqueda con texto. Falta regresión de CS-02.|
| Seguridad |10|2|4|.gitignore excluye .env y configuración MCP. Falta control de archivos versionados.|

**BEFORE: 43/100.** Las tres fricciones principales son descubrir el límite del módulo, determinar cuándo terminar y comprobar automáticamente qué archivos sensibles se versionan.

## AFTER

| Dimensión | Peso | Nota | Puntos | Evidencia y límite |
|---|---:|---:|---:|---|
| Navegación |15|4|12|README y mapa conectan tarea, módulo y pruebas. Sólo se evaluó una tarea.|
| Instrucciones |15|4|12|AGENTS.md incluye fuentes, comandos, cierre y condiciones de intervención.|
| Build/run/test |15|5|15|Comando único ejecutado en Windows y en GitHub Actions sobre Linux.|
| Arquitectura |10|4|8|ARCHITECTURE.md ubica el límite de I/O y la interfaz. No hay prueba de arquitectura.|
| Trazabilidad |10|4|8|CR-02 enlaza FR-01 y CS-02. La relación semántica requiere revisión.|
| Automatización |10|5|10|Gate de índice probado con .env sintético y workflow compartido.|
| Pruebas/evidencia |15|5|15|Reportes comparables, regresiones por rama y sonda independiente.|
| Seguridad |10|4|8|Gate de rutas conocidas y autorización documentada. El control no detecta secretos arbitrarios.|

**AFTER: 88/100. Delta: +45 puntos.** La nota corresponde a la rúbrica del repositorio. La eficacia del agente se evalúa aparte con los resultados de los dos ensayos.
