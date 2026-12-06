# Apartados de requisitos

Este paquete contiene únicamente el aporte de requisitos, priorización, conflictos y revisión de correspondencia con el modelo de Gilmar. No contiene ni modifica `main.tex`, `main.pdf`, el modelo conceptual ni los resultados originales de Gilmar.

## Organización

Los CSV van en `PE-U2/datos/`. Los cuatro archivos LaTeX y sus PDF van en `PE-U2/resultados/`. Conservar los nombres y rutas del paquete. No subir archivos `.aux`, `.log` o `.out`.

## Compilación individual

Desde `PE-U2/resultados`, ejecutar dos veces el comando correspondiente:

```bash
pdflatex requisitos_candidatos.tex
pdflatex priorizacion_moscow.tex
pdflatex conflictos_requisitos.tex
pdflatex correspondencia_modelo.tex
```

No requieren BibTeX ni imágenes externas. Usan los paquetes del informe general. Los cuatro PDF fueron compilados y también se comprobó su incorporación conjunta mediante `input` en un documento de prueba.

Cada archivo detecta los comandos de tabla del informe principal: al compilarlo individualmente utiliza su preámbulo y cierre; al incorporarlo en el informe usa el formato del documento principal. La bibliografía independiente solo incluye las referencias citadas en cada apartado.

## Integración posterior, a cargo del equipo

Cuando se prepare la integración, estos son los apartados a incorporar:

```latex
\input{resultados/requisitos_candidatos.tex}
\input{resultados/priorizacion_moscow.tex}
\input{resultados/conflictos_requisitos.tex}
\input{resultados/correspondencia_modelo.tex}
```

Esta instrucción no exige modificar ahora el archivo principal. Las claves de las citas son las del informe de Gilmar: `ieee29148`, `moscow` y `kano1984`. El resumen Kano dentro de priorización sirve para justificar decisiones. Revisar posibles repeticiones con el apartado Kano de Gilmar al integrar.

## Fuentes utilizadas

- Transcripción PI-01, preguntas y marcas temporales señaladas en el catálogo y los conflictos.
- CSV del cuestionario complementario y de Kano aportados en `PE-U2_Gilmar.zip`: 23 y 16 registros, respectivamente.
- Modelo conceptual editable y definición de sus once clases en `modelos/generar_modelo.py`, aportados en el mismo paquete.

Los CSV originales de cuestionario y Kano siguen siendo aportes de su responsable y no se duplican aquí. Deben conservarse en el repositorio para respaldar la consolidación. El CSV de requisitos contiene 47 registros candidatos, no 47 acuerdos aprobados.

## Qué está elaborado y qué queda por acordar

Se elaboraron el catálogo trazable, la priorización y su contraste con seis características Kano, el análisis de dos conflictos y la revisión documental del modelo. No se acredita una reunión de coordinación con Gilmar ni se modifica su diagrama.

En C-01 no consta un acuerdo final sobre el reparto de servicios y la estrategia queda propuesta. En C-02 consta que la propietaria revisó los comprobantes y aclaró el pago atribuido a otro estudiante. Este relato no equivale a una negociación realizada por el equipo.

La aceptación de fórmulas, prioridades y cambios al modelo, la validación de los umbrales de calidad y la integración final siguen pendientes de acciones reales. La disponibilidad de una sola entrevista tampoco cumple por sí misma el mínimo de tres entrevistas de la guía.

## Matrices CSV y verificaciones

Se entregan las matrices en CSV UTF-8 con BOM, sin Excel. El catálogo conserva 47 candidatos, con 18 Must, 21 Should y 8 Could. `priorizacion_moscow.csv` ofrece la vista por prioridad. `trazabilidad_cuestionario.csv` reproduce las doce decisiones de consolidación documentadas. `comparacion_kano_moscow.csv` conserva las seis características Kano y las propuestas relacionadas.

`datos/verificar_aporte.py` comprueba integridad, IDs, prioridades y referencias entre matrices. `datos/verificar_fuentes.py` recalcula las fuentes existentes del repositorio y verifica sus huellas. Las verificaciones no acreditan autenticidad de participantes ni aceptación de requisitos.

## Subida

Copiar únicamente los archivos de este aporte, combinando carpetas con las existentes. No sustituir el directorio PE-U2 completo. El procedimiento para Claude y el plan de 14 commits se entregan en la raíz del ZIP, fuera del contenido del repositorio. Los commits agrupan matrices, documentos, reproducción, trazabilidad y guías. Omitir grupos sin cambios, sin fabricar commits vacíos. Mantener la identidad real de la cuenta y su firma configurada.

## Verificación del paquete

Los cuatro documentos se recompilaron correctamente con Tectonic. Los recálculos de las fuentes originales de Gilmar coinciden con los 23 registros del cuestionario, los 16 de Kano y sus frecuencias. También se comprobó la coherencia del catálogo, las prioridades y las referencias entre matrices. El plan incluye exactamente los 20 archivos del aporte.
