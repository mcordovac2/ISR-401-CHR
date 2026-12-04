# FORM-TL-03 — Taller de casos de uso del PFC en herramienta CASE

**Asignatura:** Ingeniería de Requerimientos (ISR-401)  
**Curso:** 4to Software «A»  
**Docente:** Dr. Gleiston Guerrero  
**Equipo:** CHR  
**Modalidad:** Grupal, formativa  
**Actividad vinculada:** TA-PFC-E2

El docente autorizó realizar el último commit hasta el **lunes 7 de diciembre de 2026 a las 23:59**, hora de Ecuador.

## Objetivo

Modelar los casos de uso del PFC a partir de los requisitos elicitados y especificar los flujos de tres casos para su revisión antes de TA-PFC-E2.

## Distribución del trabajo

| Integrante | Responsabilidad | Aporte al repositorio |
|---|---|---|
| Mayra Lucila Córdova Carreño | Redactar una especificación de caso de uso e integrar el informe del equipo en LaTeX. | `main.tex` y `main.pdf` |
| Gilmar Javier Herrera Morán | Elaborar el diagrama en la herramienta CASE y redactar una especificación de caso de uso. Justificar las relaciones `«include»` y `«extend»` que se utilicen. | Modelo editable, figura del diagrama y su especificación |
| Jordy Fabián Rivas Bodero | Redactar una especificación de caso de uso y las dos historias de usuario equivalentes. Verificar la compilación desde una copia del repositorio y preparar la carátula para el SGA. | Su especificación, las dos historias y la carátula para el SGA |

El equipo acuerda los actores, el límite del sistema, los casos del diagrama y los tres casos que se especificarán. Cada integrante registra sus aportes con sus propios commits.

## Entregables

- Modelo editable con al menos seis casos de uso, actores, límite del sistema y relaciones de inclusión y extensión justificadas.
- `main.tex` con tres especificaciones completas y dos historias de usuario vinculadas a dos de esos casos.
- `main.pdf` compilado y los archivos fuente necesarios para regenerarlo.

Cada especificación incluye el nombre del caso, los actores, las precondiciones, el flujo principal, los flujos alternativos, las excepciones y las postcondiciones. Los pasos se redactan con sujeto y verbo, sin detalles de interfaz.

## Compilación del informe

**Configuración prevista:** pdfLaTeX mediante `latexmk`, con una distribución TeX Live o MiKTeX.

Desde la raíz del repositorio clonado:

```bash
cd PFC/FORM-TL-03
latexmk -pdf main.tex
```

El comando genera `main.pdf`. Antes de la entrega, se verificará la compilación y se registrarán aquí las dependencias que use la versión final de `main.tex`.

## Entrega en el SGA

Subir un único PDF de una página con los nombres de los integrantes, el código y nombre de la actividad, la fecha límite y la URL completa del repositorio en una sola línea:

https://github.com/mcordovac2/ISR-401-CHR
