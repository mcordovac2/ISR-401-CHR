# Integración posterior del aporte

Los cuatro documentos de `resultados/` compilan individualmente y admiten integración mediante `input`. Cada uno contiene su bibliografía independiente. Las claves usadas en el informe del equipo son `ieee29148`, `moscow` y `kano1984`.

La persona que integre debe revisar duplicaciones con el apartado Kano existente y añadir, en el lugar correspondiente:

```latex
\input{resultados/requisitos_candidatos.tex}
\input{resultados/priorizacion_moscow.tex}
\input{resultados/conflictos_requisitos.tex}
\input{resultados/correspondencia_modelo.tex}
```

Estas líneas son una guía para la integración posterior. La subida actual incorpora los apartados independientes. El informe principal y su PDF se conservan.

Los datos de origen necesarios para el recálculo son `datos/respuestas_cuestionario.csv` y `datos/respuestas_kano.csv`, aportados por Gilmar, disponibles en su paquete y esperados en el repositorio. No se incluyen copias que puedan reemplazar una versión posterior. `modelos/modelo_conceptual.drawio`, su PNG y `modelos/generar_modelo.py` pertenecen al modelo existente. La correspondencia documenta propuestas de revisión, sin cambiar ese modelo.

Desde `PE-U2`, ejecutar `python datos/verificar_fuentes.py` para comparar los datos originales con los resultados documentados. Si faltan o cambiaron, resolver esa diferencia antes de publicar las conclusiones. Los 23 registros del cuestionario y los 16 de Kano no se suman como personas únicas.

Para compilar los apartados, desde `PE-U2/resultados`, ejecutar dos veces `pdflatex -interaction=nonstopmode -halt-on-error NOMBRE.tex` para cada uno de los cuatro archivos. No necesitan BibTeX.

Las prioridades y ajustes son propuestas pendientes de validación. No se acredita una reunión ni una negociación realizada por el equipo. La revisión del modelo es documental. El requisito de tres entrevistas sigue pendiente con la única entrevista PI-01 disponible.
