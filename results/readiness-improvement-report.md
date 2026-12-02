# Readiness improvement report

Frida Pineda Alvarado, Ingeniería de Software, UADY.

## Método

Reutilicé la biblioteca de búsqueda de ADA-06 en su commit 8cac69d. Antes de medir, traduje los dos criterios existentes al inglés y fijé CR-02 en TASK_UNDER_TEST.md. Etiqueté esa base común como ada08-baseline. Abrí dos worktrees y dos sesiones efímeras de Codex CLI. Ambas recibieron el mismo prompt, tarea, código y pruebas iniciales. BEFORE quedó guardado en trial-before. La rama trial-after partió de la etiqueta y recibió únicamente las mejoras operativas antes del segundo ensayo. Comprobé la igualdad de SPEC.md, TASK_UNDER_TEST.md, src/ y tests/ con git diff.

## Mejoras

| ID | Categoría | Fricción inicial | Cambio y evidencia |
|---|---|---|---|
| I-01 | Context | El lector debía inferir cómo cerrar la tarea. | AGENTS.md establece fuentes, comandos y evidencia de cierre. |
| I-02 | Navigation | La ubicación del comportamiento se infería al inspeccionar el módulo. | docs/REPO_MAP.md conecta pregunta, ruta y prueba. |
| I-03 | Executable Knowledge | unittest cubría comportamiento, sin verificar estructura del repo. | scripts/verify_repo.py comprueba sintaxis, contrato y suite con un comando. |
| I-04 | Guardrail | Un archivo ignorado todavía podía versionarse con git add -f. | En un clon temporal, indexé un .env ficticio y el contrato devolvió 1 mostrando sólo su ruta. |
| I-05 | CI Check | El resultado dependía del entorno del agente. | GitHub Actions ejecutó el mismo comando con Python 3.12 en Linux. |
| I-06 | Human Gate | La autoridad sobre cambios de interfaz y publicación era implícita. | AGENTS.md pide autorización humana para estas acciones. |
| I-07 | Test | Faltaban pruebas de aceptación para CS-02. | Cada agente añadió sus regresiones después de iniciar su ensayo. Las pruebas nuevas quedaron fuera del punto de partida de AFTER. |

## Reflexión individual

1. El principal obstáculo inicial fue decidir qué comprobaciones bastaban para cerrar CR-02. La búsqueda de archivos fue breve gracias al tamaño del proyecto.
2. Tuve que identificar quién era dueño de la normalización y qué prueba protegía el orden. El comando unittest ya estaba documentado en README.
3. El mayor impacto fue el comando integral de verificación porque permite repetir el mismo conjunto de controles en otra computadora.
4. En AGENTS.md dejé navegación, comandos, límites y condiciones de cierre. Los criterios del producto viven en SPEC.md.
5. Convertí la exclusión de archivos sensibles versionados en un chequeo sobre el índice de Git.
6. Un mapa corto que vincula una pregunta con una ruta me resultó más útil que repetir en varios archivos la misma especificación.
7. Si un adaptador de agente duplica criterios, un cambio posterior puede dejar dos instrucciones contradictorias.
8. El agente, una persona y CI comparten análisis de sintaxis, contrato de archivos, detección de rutas sensibles y pruebas unitarias.
9. Cambiar el contrato público o resolver requisitos contradictorios todavía requiere una decisión humana.
10. La evidencia más clara del AFTER es que su comando de cierre también comprueba estructura y permisos de versionado. Los reportes conservan la trayectoria de ambos ensayos.
11. Una persona que entra al equipo puede ubicar dónde modificar el filtro y cómo probarlo desde el mapa.
12. El modelo predeterminado de la CLI y la variabilidad entre sesiones pueden afectar la exploración. Una ejecución por condición y un proyecto pequeño limitan la generalización.
13. Para mi proyecto final conservaría el mapa breve, las fuentes normativas independientes y un único comando compartido por CI.

[Verificación remota de los controles](https://github.com/frida348/ada-08-agent-ready-repository/actions/runs/46831253694)

## Indicadores observados

| Indicador | BEFORE | AFTER |
|---|---:|---:|
| Preguntas de aclaración | 0 | 0 |
| Comandos desconocidos | 0 | 0 |
| Ejecuciones con exit distinto de 0 | 1 | 1 |
| Supuestos incorrectos identificados | 0 | 0 |
| Archivos modificados fuera del alcance | 0 | 0 |
| Invocaciones exitosas de pruebas o verificación | 2 | 2 |
| Resultado de aceptación | PASS | PASS |

En ambos ensayos el fallo fue intencional: las regresiones fallaron antes de corregir la función. BEFORE ejecutó unittest. AFTER también ejecutó verify_repo.py, que comprueba sintaxis, documentos esenciales y rutas sensibles. En ambos casos el diff quedó limitado a la función de búsqueda y su archivo de pruebas. El experimento demuestra una verificación más amplia; el número de aclaraciones se mantuvo en cero.
