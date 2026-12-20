# Fase 4 · Framework de verificación para integrar modelos de Hugging Face
## Objetivo y unidad de análisis
El equipo decide si puede integrar una revisión concreta de un modelo en un entorno reproducible. La muestra comprende 80 modelos asociados a 41 entornos. Se inventaría y escanea cada entorno distinto una vez por corte de bases. Cada modelo conserva su propia revisión, formato y requisitos de carga. Un hallazgo del entorno se vincula a los modelos que lo usan sin contarlo como una observación independiente por modelo.

## Checklist y flujo reproducible
| Etapa | Control que debe verificar el responsable | Evidencia que conserva |
|---|---|---|
| Adquisición | Identificar repositorio, commit, archivos, formato y necesidad de código remoto. Revisar formatos de carga y código antes de autorizar su uso. | Manifiesto modelo–revisión–entorno y hashes de archivos seleccionados |
| Construcción | Fijar imagen base y versiones, reconstruir el entorno y comparar el inventario con el lock original. | ID de imagen, versión de Python, lock y diferencias |
| Inventario | Generar con Syft el SBOM CycloneDX de la imagen. Verificar que cada componente investigado tenga nombre, versión y ubicación. | SBOM, versión de Syft e ID del entorno |
| Detección | Ejecutar Grype sobre el SBOM y Dependency-Check sobre los archivos de dependencias. Registrar fecha, base, versiones, cobertura de entradas y código de salida de cada herramienta. | Dos reportes, logs y estado de sus bases |
| Revisión | Agrupar por entorno, componente, versión y CVE. Resolver alias GHSA/OSV, contrastar con el aviso del mantenedor, registrar fuente, versión y valor CVSS. Revisar desacuerdos y paquetes incluidos dentro de otros. | Tabla de coincidencias, ubicación y decisión razonada |
| Mitigación | Construir B a partir de A, actualizar la dependencia seleccionada y documentar cambios transitivos. Comprobar compatibilidad de Python y coherencia de dependencias. | Locks A/B, IDs, diferencias y resultado de pip check |
| Verificación | Reescanear A y B con la misma base vigente. Ejecutar la misma prueba funcional en ambos con red deshabilitada. Para afirmar compatibilidad del modelo, añadir inferencia con la revisión y una entrada fija. | Alertas por par, firma de base, alcance y resultado de la prueba |
| Integración | Decidir sobre la revisión e imagen exactas. Archivar la decisión y reabrirla al cambiar artefactos o avisos. | Responsable, fecha, decisión, excepciones y próxima revisión |

## Reglas de decisión propuestas
Un análisis fallido, una base inválida, un componente sin atribuir o un puntaje pendiente requieren revisión. Una ejecución incompleta nunca se convierte en un cero de vulnerabilidades. Se retiene la promoción automática ante un hallazgo alto o crítico aplicable sin resolver. Una excepción requiere justificación, responsable y vencimiento. Para gravedad crítica (9,0–10,0), priorizar corrección o sustitución y repetir análisis y prueba. Para alta (7,0–8,9), planificar actualización compatible y verificarla antes de promover. Para media (4,0–6,9), programar tratamiento según exposición. Para baja (0,1–3,9), registrar y vigilar. Estas reglas son propuestas del proyecto.

## Aplicación al corte de fase 3
| Caso | Resultado observado | Decisión para el hallazgo |
|---|---|---|
| M03 · Eef2ddbfa · CVE-2024-3568 | Grype reportó el alias GHSA-37q5-v5qm-c9v8 con Transformers 4.30.2 y dejó de reportarlo con 4.38.0. Tokenizers pasó de 0.13.3 a 0.15.2. La prueba de configuración pasó en ambos entornos. | Cerrar la verificación de esta alerta para el par evaluado. La inferencia del modelo y la explotabilidad quedan sin evaluar. |
| M01 · E409d5760 · CVE-2026-11816 | Falló la construcción de B. Keras 3.14.0 requiere Python ≥3.11. | Retener. Evaluar migración de intérprete como intervención separada y repetir la comparación. |
| M51 · E6610e1c8 · CVE-2026-23949 | La consulta de metadatos de distribución en A falló para jaraco-context. | Retener. Localizar el componente en el SBOM o informe original, identificar su paquete contenedor si corresponde y decidir qué actualizar. |

Una de tres comparaciones terminó. El conjunto fue intencional y este conteo describe la ejecución. La evidencia respalda la desaparición de una alerta en el par M03 y la conservación de una operación básica de la biblioteca. La hipótesis original sobre explotabilidad continúa sin evaluar.

## Propuesta de integración en GitHub Actions
Al cambiar una revisión o el lock, el trabajo de adquisición registra procedencia. El trabajo de construcción produce una imagen identificada por digest. Dos trabajos de escaneo consumen la imagen inventariada y el lock correspondiente. Un trabajo de revisión conserva resultados incluso ante fallos y deriva los casos abiertos a mitigación. El trabajo final exige revisión del conjunto de hallazgos y pruebas antes del despliegue. Una ejecución programada vuelve a evaluar las imágenes ante nuevos avisos.

El YAML incluido implementa únicamente el control de cierre de casos sobre un CSV previamente generado. Para probarlo, copiar el workflow y el script conservando sus rutas y colocar el CSV como evidencia/resultados.csv. Ejecutar manualmente desde Actions sobre una rama de confianza. Un fallo esperado señala casos abiertos. Este control parcial complementa los trabajos propuestos de adquisición, escaneo y autorización global. El CSV debe proceder de un productor de evidencia confiable.

## Correspondencia con NIST SP 800-204D
La identificación de revisión e imagen aporta procedencia. Los inventarios y reportes vinculan los componentes con los artefactos de construcción. Las pruebas y decisiones conservadas documentan el paso entre construcción, prueba y entrega. La correspondencia es de diseño. La implementación integral y su validación en un repositorio CI/CD quedan pendientes.

Referencia: Chandramouli, Kautz y Torres-Arias (2024), Strategies for the Integration of Software Supply Chain Security in DevSecOps CI/CD Pipelines. https://doi.org/10.6028/NIST.SP.800-204D
