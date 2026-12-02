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
