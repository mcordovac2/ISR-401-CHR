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

## Objetivo

Modelar los casos de uso del PFC a partir de los requisitos elicitados y especificar tres de ellos para su revisión antes de TA-PFC-E2.

## Distribución del trabajo

| Integrante | Especificación individual | Responsabilidad adicional |
|---|---|---|
| Mayra Lucila Córdova Carreño | Redactar uno de los tres casos de uso seleccionados. | Integrar las tres especificaciones, el diagrama y las historias de usuario en `main.tex`. Compilar y publicar `main.pdf`. |
| Gilmar Javier Herrera Morán | Redactar uno de los tres casos de uso seleccionados. | Construir el diagrama en la herramienta CASE a partir de lo acordado por el equipo. Subir el modelo editable y la figura para el informe. |
| Jordy Fabián Rivas Bodero | Redactar uno de los tres casos de uso seleccionados. | Redactar las dos historias de usuario. Verificar la compilación desde una copia del repositorio, documentar los pasos y preparar la carátula para el SGA. |

Los tres integrantes revisan los requisitos del PFC, definen los actores y el límite del sistema, acuerdan los casos del diagrama y justifican las relaciones `«include»` y `«extend»`. También eligen cuáles tres casos se especificarán, quién redactará cada uno y a cuáles dos corresponderán las historias de usuario. Cada integrante registra sus aportes mediante sus propios commits.

## Entregables en GitHub

- Modelo editable del diagrama UML con al menos seis casos de uso, actores, límite del sistema y relaciones de inclusión y extensión justificadas.
- `main.tex` con tres especificaciones completas y dos historias de usuario vinculadas a dos de los casos especificados.
- `main.pdf` compilado y los archivos fuente necesarios para reproducirlo.

Cada especificación incluye el nombre del caso, los actores, las precondiciones, el flujo principal, los flujos alternativos, las excepciones y las postcondiciones. Los pasos se redactan con sujeto y verbo, sin detalles de interfaz.

## Compilación del informe

La configuración prevista usa pdfLaTeX mediante `latexmk`, con una distribución TeX Live o MiKTeX. Desde la raíz del repositorio clonado:

```bash
cd PFC/FORM-TL-03
latexmk -pdf main.tex
```

El comando genera `main.pdf`. Antes de la entrega, se verificarán estos pasos y se registrarán aquí las dependencias de la versión final del informe.

## Entrega en el SGA

Subir un único PDF de una página con los nombres de los integrantes, el código y nombre de la actividad, la fecha límite y la URL completa del repositorio en una sola línea.

https://github.com/mcordovac2/ISR-401-CHR
