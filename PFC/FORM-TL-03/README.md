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

El 5 de diciembre de 2026, Anderson Jeampiere Naranjo Flores se incorporó al equipo CHR debido a que los otros dos integrantes de su equipo original se retiraron de la asignatura de Ingeniería de Requerimientos. Su incorporación se registró en GA-PE-02 y se aplica también a este taller.

- **Usuario de GitHub:** `AnderJM`
- **Correo institucional asociado a GitHub:** `anaranjof2@uteq.edu.ec`

Jordy Fabián Rivas Bodero dejó de participar en el GA-TL-03. Las actividades pendientes se redistribuyeron entre Mayra, Gilmar y Anderson. Los aportes previos conservan su autoría en el historial del repositorio.

## Objetivo

Modelar los casos de uso del Sistema de Gestión de Arriendos y Residencias Estudiantiles a partir de los requisitos elicitados en GA-PE-02 y especificar tres de ellos para su revisión antes de TA-PFC-E2.

## Distribución del trabajo

| Integrante | Caso de uso asignado | Responsabilidad adicional |
|---|---|---|
| Mayra Lucila Córdova Carreño | Registrar reporte de daño (RF-21 y RF-36). | Integrar las tres especificaciones, el diagrama y las historias de usuario en `main.tex`. Compilar y publicar `main.pdf`. |
| Gilmar Javier Herrera Morán | Publicar ficha de habitación (RF-05 y RF-06). | Construir el diagrama en la herramienta CASE y subir el modelo editable y las exportaciones en PDF y PNG. |
| Anderson Jeampiere Naranjo Flores | Registrar pago de arriendo (RF-14 y RF-30). | Redactar las dos historias de usuario, documentar la verificación de compilación de su aporte y preparar la carátula para el SGA. |

El equipo revisó los requisitos del PFC, definió los actores y el límite del sistema, y justificó las relaciones `«include»` y `«extend»`. Las historias de usuario corresponden a «Registrar pago de arriendo» y «Registrar reporte de daño». Los aportes individuales se registran en el historial de commits.

## Entregables en GitHub

| Archivo | Contenido |
|---|---|
| [`main.tex`](main.tex) | Fuente LaTeX del informe integrado, con tres especificaciones de casos de uso y dos historias de usuario. |
| [`main.pdf`](main.pdf) | Informe final compilado. |
| [`modelo-casos-de-uso.drawio`](modelo-casos-de-uso.drawio) | Modelo UML editable en diagrams.net. |
| [`diagrama-casos-de-uso.pdf`](diagrama-casos-de-uso.pdf) | Figura que `main.tex` incorpora al informe. |
| [`diagrama-casos-de-uso.png`](diagrama-casos-de-uso.png) | Exportación del diagrama en formato de imagen. |

El diagrama contiene diez casos de uso e identifica los actores, el límite del sistema y las relaciones entre casos. Cada especificación incluye el nombre del caso, los actores, las precondiciones, el flujo principal, los flujos alternativos, las excepciones y las postcondiciones.

### Archivos complementarios

| Carpeta | Contenido |
|---|---|
| [`aportes/anderson/`](aportes/anderson/) | Especificación del registro de pago, historias de usuario, archivos fuente, PDF del aporte y documentación de compilación y revisión. |
| [`entrega_sga/`](entrega_sga/) | Carátula del taller disponible en [PDF](entrega_sga/SGA_FORM_TL03.pdf) y como [fuente LaTeX](entrega_sga/SGA_FORM_TL03.tex). |

## Compilación del informe

**Compilador:** pdfLaTeX.  
**Archivo principal:** `main.tex`.  
**Figura requerida:** `diagrama-casos-de-uso.pdf`, en la misma carpeta que `main.tex`.

### En Overleaf

1. Crear un proyecto y subir `main.tex` y `diagrama-casos-de-uso.pdf` a la raíz del proyecto.
2. Seleccionar `main.tex` como documento principal y `pdfLaTeX` como compilador.
3. Pulsar **Recompilar** y descargar el informe generado como `main.pdf`.

### Desde una copia local del repositorio

Se requiere TeX Live o MiKTeX con `latexmk` y los paquetes `inputenc`, `fontenc`, `babel` con soporte para español, `lmodern`, `geometry`, `microtype`, `xcolor` con la opción `table`, `tabularx`, `enumitem`, `fancyhdr` y `graphicx`.

Desde la raíz del repositorio clonado, ejecutar:

```bash
cd PFC/FORM-TL-03
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

El informe se genera como `main.pdf` en `PFC/FORM-TL-03/`.

### Verificación de compilación del aporte de Anderson

Los comandos, dependencias y resultados de la comprobación del aporte individual se documentaron en [`aportes/anderson/COMPILACION.md`](aportes/anderson/COMPILACION.md) sobre el commit `d018b87a96acb51da9339a6c32a713383ff69082`.

El informe final integra la especificación «Registrar pago de arriendo» y las dos historias de usuario. La observación registrada en [`aportes/anderson/REVISION_COHERENCIA.md`](aportes/anderson/REVISION_COHERENCIA.md) se atendió en el diagrama actualizado. El arrendador registra el pago conforme a RF-14, y el estudiante consulta la confirmación y el comprobante cuando está disponible.

## Entrega en el SGA

La entrega en el SGA se realizó mediante una carátula de una página con el enlace al repositorio. La incorporación de Anderson quedó documentada en GitHub después del cierre de edición de la carátula en el SGA.

https://github.com/mcordovac2/ISR-401-CHR
