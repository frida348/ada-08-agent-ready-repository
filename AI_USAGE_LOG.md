# Registro de uso de IA

Frida Pineda Alvarado. 2 de diciembre de 2026. Herramientas: Codex y dos sesiones efímeras de Codex CLI.

| Etapa | Objetivo y aporte de IA | Decisión de diseño e impacto |
|---|---|---|
| Auditoría | Inspeccionar el ejemplo existente y puntuar ocho dimensiones. | Conservé el comando unittest ya documentado y valoré como brecha la ausencia de una verificación integral. |
| Experimento | Ejecutar CR-02 dos veces sobre la misma base. | Fijé el cambio y los criterios antes de ambos ensayos. Comparé las rutas funcionales con Git. |
| Instrucciones | Diseñar el contrato operativo. | Dejé el comportamiento en SPEC.md y usé AGENTS.md para comandos y condiciones de cierre. |
| Conocimiento implícito | Identificar quién interpreta la consulta. | Documenté la responsabilidad del módulo en ARCHITECTURE.md y su ubicación en el mapa. |
| Guardrail | Convertir la exclusión de archivos sensibles en software. | Elegí comprobar rutas versionadas y probé el rechazo con un archivo ficticio en un clon separado. |
| CI | Compartir verificación entre Windows y Linux. | El workflow invoca el mismo script que el agente y sólo pide permisos de lectura. |
| AFTER | Contrastar ejecuciones y resultados. | Ambas suites pasaron. Atribuí la mejora al alcance de la evidencia y conservé las corridas y ramas para revisión. |
| Evaluación | Distinguir cumplimiento técnico y aprobación. | La revisión del contrato público y la decisión de publicar requieren intervención humana. |

La redacción y la ejecución se realizaron con asistencia de IA. La reflexión queda disponible para revisión personal.
