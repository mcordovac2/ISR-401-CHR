# FORM-TL-03 — Taller de casos de uso del PFC en herramienta CASE

| Dato | Información |
|---|---|
| Asignatura | Ingeniería de Requerimientos (ISR-401) |
| Curso | 4to Software «A» |
| Docente | Dr. Gleiston Guerrero |
| Equipo | CHR |
| Modalidad | Grupal, formativa |
| Actividad vinculada | TA-PFC-E2 |

El docente autorizó realizar el último commit hasta el **lunes 7 de diciembre de 2026 a las 23:59**, hora de Ecuador.

## Integrantes

| N.º | Apellidos y nombres | Usuario de GitHub |
|---|---|---|
| 1 | Córdova Carreño Mayra Lucila | `mcordovac2` |
| 2 | Herrera Morán Gilmar Javier | `GilmaR2006` |
| 3 | Naranjo Flores Anderson Jeampiere | `AnderJM` |

### Actualización de la conformación del equipo

El 5 de diciembre de 2026, Anderson Jeampiere Naranjo Flores se incorporó al equipo CHR, debido a que los otros dos integrantes de su equipo original se retiraron de la asignatura de Ingeniería de Requerimientos. Su incorporación se registró en GA-PE-02 y se aplica también a este taller.

- **Usuario de GitHub:** `AnderJM`
- **Correo institucional asociado a GitHub:** `anaranjof2@uteq.edu.ec`

Jordy Fabián Rivas Bodero deja de participar en el GA-TL-03. Las actividades pendientes se redistribuyen entre Mayra, Gilmar y Anderson. Los aportes previos conservan su autoría en el historial del repositorio.

## Objetivo

Modelar los casos de uso del Sistema de Gestión de Arriendos y Residencias Estudiantiles a partir de los requisitos elicitados en GA-PE-02 y especificar tres de ellos para su revisión antes de TA-PFC-E2.

## Distribución del trabajo

| Integrante | Caso de uso asignado | Responsabilidad adicional |
|---|---|---|
| Mayra Lucila Córdova Carreño | Registrar reporte de daño (RF-21 y RF-36). | Integrar las tres especificaciones, el diagrama y las historias de usuario en `main.tex`. Compilar y publicar `main.pdf`. |
| Gilmar Javier Herrera Morán | Publicar ficha de habitación (RF-05 y RF-06). | Construir el diagrama en la herramienta CASE a partir de lo acordado por el equipo. Subir el modelo editable y la figura para el informe. |
| Anderson Jeampiere Naranjo Flores | Registrar pago de arriendo (RF-14 y RF-30). | Redactar las dos historias de usuario vinculadas a los casos que acuerde el equipo. Verificar la compilación desde una copia del repositorio, documentar los pasos y preparar la carátula para el SGA. |

Los tres integrantes revisan los requisitos del PFC, definen los actores y el límite del sistema, acuerdan los casos del diagrama y justifican las relaciones `«include»` y `«extend»`. También acuerdan a cuáles dos especificaciones corresponderán las historias de usuario y revisan que el modelo y el informe coincidan. Cada integrante registra sus aportes mediante sus propios commits.

## Entregables en GitHub

- Modelo editable del diagrama UML con al menos seis casos de uso, actores, límite del sistema y relaciones de inclusión y extensión justificadas.
- `main.tex` con tres especificaciones completas y dos historias de usuario vinculadas a dos de los casos especificados.
- `main.pdf` compilado y los archivos fuente necesarios para reproducirlo.

Cada especificación incluye el nombre del caso, los actores, las precondiciones, el flujo principal, los flujos alternativos, las excepciones y las postcondiciones. Los pasos se redactan con sujeto y verbo, sin detalles de interfaz.

## Compilación del informe

La configuración prevista usa pdfLaTeX mediante `latexmk`, con una distribución TeX Live o MiKTeX. Desde la raíz del repositorio clonado, ejecutar:

```bash
cd PFC/FORM-TL-03
latexmk -pdf main.tex
```

El comando genera `main.pdf`. Antes de la entrega, se verificarán estos pasos y se registrarán aquí las dependencias de la versión final del informe.

### Verificación de compilación del aporte de Anderson

Los comandos, dependencias y resultados de la comprobación están en [`aportes/anderson/COMPILACION.md`](aportes/anderson/COMPILACION.md), verificada sobre el commit `d018b87a96acb51da9339a6c32a713383ff69082`.

La integración en `main.tex` de la especificación Registrar pago de arriendo y de las dos historias de usuario es una propuesta para revisión de Mayra, responsable de la integración. Queda pendiente el ajuste UML del actor de pagos: RF-14 asigna el registro al propietario (Arrendador), mientras el diagrama actual asocia Registrar pago de arriendo al estudiante. El modelo editable y las figuras de Gilmar se conservan sin cambios hasta que el equipo revise la corrección (ver [`aportes/anderson/REVISION_COHERENCIA.md`](aportes/anderson/REVISION_COHERENCIA.md)).

## Entrega en el SGA

Subir un único PDF de una página con los nombres de los tres integrantes actuales, el código y nombre de la actividad, la fecha límite y la URL completa del repositorio en una sola línea.

https://github.com/mcordovac2/ISR-401-CHR
