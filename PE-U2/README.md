# GA-PE-02 - SUM

## PE-U2 — Práctica experimental: Elicitación y análisis de requisitos

### Datos informativos

- **Universidad:** Universidad Técnica Estatal de Quevedo (UTEQ).
- **Facultad:** Ciencias de la Computación.
- **Carrera:** Software.
- **Asignatura:** Ingeniería de Requerimientos (ISR-401).
- **Curso:** 4to Software "A".
- **Docente:** Dr. Gleiston Cicerón Guerrero Ulloa.
- **Unidad:** II — Elicitación y Análisis de Requisitos.
- **Modalidad:** Grupal.
- **Equipo:** CHR.

## Integrantes

| N.º | Apellidos y nombres |
|---|---|
| 1 | Córdova Carreño Mayra Lucila |
| 2 | Herrera Morán Gilmar Javier |
| 3 | Rivas Bodero Jordy Fabián |

## Descripción

Este directorio reúne los archivos correspondientes a la práctica experimental de la Unidad II de la asignatura Ingeniería de Requerimientos, orientada a la aplicación de técnicas de elicitación y análisis de requisitos sobre el Proyecto Formativo de Curso (PFC).

## Objetivo

Aplicar técnicas de elicitación y análisis de requisitos mediante la participación de personas reales del dominio, la consolidación, clasificación y priorización de requisitos, el modelado conceptual y la negociación de conflictos entre partes interesadas.

## Desarrollo de la actividad

1. Ajuste del plan de elicitación a partir de FORM-TL-02.
2. Aplicación de tres entrevistas a personas reales con roles distintos del dominio.
3. Aplicación de una segunda técnica de elicitación.
4. Consolidación de al menos 25 requisitos con trazabilidad hacia sus fuentes.
5. Clasificación y priorización mediante MoSCoW y Kano, incluyendo la comparación de sus resultados.
6. Elaboración del modelo conceptual del dominio.
7. Identificación, clasificación y resolución de conflictos entre partes interesadas.
8. Elaboración de conclusiones sobre la información obtenida y los aspectos pendientes de elicitar.

## Productos entregables

| Producto | Requisito mínimo |
|---|---|
| Informe de la práctica | 12 a 20 páginas de contenido |
| Entrevistas | 3 entrevistas a personas con roles distintos |
| Segunda técnica | Cuestionario con 15 respuestas reales o taller de Design Thinking con 4 participantes |
| Requisitos | 25 requisitos clasificados y trazables |
| MoSCoW | Priorización justificada de requisitos |
| Kano | Evaluación de al menos 5 características |
| Modelo conceptual | 8 clases con atributos, asociaciones y multiplicidades, sin métodos |
| Negociación | 2 conflictos reales clasificados y con estrategias de resolución |
| Referencias | 5 referencias verificables en formato IEEE, al menos 2 de los últimos 5 años |
| Manifiesto | Registro de evidencias con huellas SHA-256 |
| Datos crudos | Mínimo 1 archivo CSV |
| Documento final | PDF compilado desde LaTeX |

## Estructura del directorio

```text
PE-U2/
├── README.md
├── main.tex
├── main.pdf
├── referencias.bib
├── evidencias/
│   └── MANIFIESTO.md
├── modelos/
└── datos/
```

## Descripción de los archivos y directorios

| Archivo o directorio | Descripción |
|---|---|
| `main.tex` | Código fuente principal del informe elaborado en LaTeX. |
| `main.pdf` | Documento final compilado. |
| `referencias.bib` | Referencias bibliográficas utilizadas en el informe. |
| `README.md` | Descripción de la actividad e instrucciones de compilación. |
| `evidencias/` | Transcripciones anonimizadas y resultados de las técnicas de elicitación. |
| `evidencias/MANIFIESTO.md` | Registro de las evidencias originales. |
| `modelos/` | Archivo fuente editable del modelo conceptual del dominio. |
| `datos/` | Archivos CSV con las respuestas crudas anonimizadas. |

## Protección de datos personales

Las evidencias originales que contienen datos personales de terceros, incluyendo consentimientos informados firmados, grabaciones de audio y video, se conservan en una carpeta institucional privada compartida con el docente.

El repositorio público contiene únicamente evidencias anonimizadas y el manifiesto correspondiente, en el cual se registra el nombre del archivo, fecha, duración y huella SHA-256.

## Compilación del documento

### Compilador

- pdfLaTeX.

### Gestor bibliográfico

- BibTeX.

### Archivo principal

- `PE-U2/main.tex`

### Requisitos de compilación

- Git.
- Una distribución LaTeX, como MiKTeX o TeX Live.
- BibTeX.
- Paquetes LaTeX declarados en el archivo `main.tex`.
- Archivos bibliográficos, figuras y demás recursos utilizados en el documento.

### Procedimiento de compilación

Clonar el repositorio:

```bash
git clone https://github.com/mcordovac2/ISR-401-CHR.git
```

Acceder al directorio de la actividad:

```bash
cd ISR-401-CHR/PE-U2
```

Ejecutar los siguientes comandos en el orden indicado:

```bash
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

El resultado de la compilación será el archivo `main.pdf`, ubicado en el directorio `PE-U2/`.

## Referencias bibliográficas

Las referencias utilizadas en el informe se registrarán en el archivo `referencias.bib`, siguiendo el formato IEEE y verificando la correspondencia de los datos bibliográficos con las fuentes originales.

## Integridad académica

El informe y los artefactos desarrollados deberán corresponder a los aportes de los integrantes del equipo y estar respaldados por evidencias reales y verificables.

La declaración de uso o no uso de herramientas de inteligencia artificial se incluirá en el informe principal, conforme a las disposiciones de la guía de evaluación.

## Entrega

El repositorio contiene los archivos fuente, las evidencias anonimizadas, los datos, el modelo conceptual y el informe compilado.

La entrega en el Sistema de Gestión Académica (SGA) se realizará mediante un único documento PDF de una página, con los datos informativos de la actividad y la URL completa del repositorio escrita en una sola línea.

## Estado de la actividad

En desarrollo.
