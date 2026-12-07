# Verificación de compilación — FORM-TL-03

Fecha de verificación: 6 de diciembre de 2026.

Repositorio: https://github.com/mcordovac2/ISR-401-CHR

Versión revisada: `d018b87a96acb51da9339a6c32a713383ff69082`.

## Procedimiento

Se clonó el repositorio en una carpeta de trabajo nueva, se comprobó su commit y se compiló el documento existente. Después se preparó una copia de integración con la especificación de pagos y las dos historias escritas directamente en main.tex. La prueba no realizó commits ni subidas al repositorio remoto.

Comandos para una instalación completa de TeX Live o MiKTeX:

```bash
git clone https://github.com/mcordovac2/ISR-401-CHR.git
cd ISR-401-CHR
git rev-parse HEAD
cd PFC/FORM-TL-03
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

Para revisar el aporte individual y la carátula después de incorporar sus carpetas, desde la raíz del repositorio:

```bash
cd PFC/FORM-TL-03/aportes/anderson
latexmk -pdf -interaction=nonstopmode -halt-on-error aporte_anderson.tex
```

Desde la raíz del repositorio, para la entrega del SGA:

```bash
cd PFC/FORM-TL-03/entrega_sga
latexmk -pdf -interaction=nonstopmode -halt-on-error SGA_FORM_TL03.tex
```

Puede ejecutarse pdfLaTeX dos veces sobre el mismo archivo si no se dispone de latexmk. No se necesita BibTeX en estos documentos.

## Dependencias

Motor pdfLaTeX, latexmk, babel con español, inputenc, fontenc, Latin Modern (`lmodern`), geometry, microtype, xcolor, tabularx y array, enumitem, fancyhdr y graphicx para el informe. La carátula requiere además hyperref. El informe del equipo necesita `diagrama-casos-de-uso.pdf` junto a main.tex. El aporte individual necesita `registrar_pago.tex` e `historias_usuario.tex` en su misma carpeta.

El entorno de comprobación incluía pdfTeX de TeX Live 2025 y latexmk. Faltaban el formato de LaTeX, el soporte español y Latin Modern. Se generó el formato y se habilitaron esas dependencias localmente para ejecutar las pruebas con pdfLaTeX. Esos ajustes del entorno no forman parte del repositorio ni son necesarios en una distribución completa. El formato local no incluía patrones de separación silábica españoles, por lo que la distribución de líneas puede variar ligeramente en otro equipo.

## Resultados observados

| Documento | Resultado de latexmk | Páginas |
|---|---|---:|
| Informe original del clon | Código de salida 0 | 4 |
| Copia de integración con el aporte | Código de salida 0 | 7 |
| Aporte individual | Código de salida 0 | 3 |
| Carátula del SGA | Código de salida 0 | 1 |

Se comprobaron el número de páginas, la presencia de los textos y la URL del repositorio en una sola línea en la carátula. Se revisaron las páginas renderizadas. Las advertencias Underfull de la tabla de relaciones del informe indican espaciado de párrafos en columnas estrechas, no errores de compilación. Esta comprobación no acredita la aprobación del contenido ni resuelve el hallazgo de actor del diagrama descrito en REVISION_COHERENCIA.md.

No subir archivos auxiliares `.aux`, `.log`, `.out`, `.fls` ni `.fdb_latexmk`. Conservar fuentes, recursos gráficos y PDF.

## Segunda comprobación antes de la subida

Fecha: 6 de diciembre de 2026, sobre el commit `d018b87a96acb51da9339a6c32a713383ff69082` con la integración de este aporte en `main.tex`. Entorno: Windows 11, MiKTeX 25.12 (MiKTeX-pdfTeX 4.23) y Latexmk 4.90, con instalación automática de paquetes habilitada. Se usaron los comandos de este documento.

| Documento | Resultado de latexmk | Páginas |
|---|---|---:|
| Informe integrado (`main.tex`) | Código de salida 0 | 7 |
| Aporte individual | Código de salida 0 | 3 |
| Carátula del SGA | Código de salida 0 | 1 |

El log del informe no registra errores ni advertencias LaTeX; solo seis avisos Underfull en la tabla de relaciones. Se revisaron las páginas renderizadas: textos, tablas, figura del diagrama y carátula de una sola página con la URL en una línea. El `main.pdf` del repositorio se regeneró en esta comprobación. Los PDF del aporte y de la carátula se conservan tal como se prepararon, ya que la recompilación produjo el mismo número de páginas.
