# Revisión de coherencia del caso Registrar pago de arriendo

Revisión realizada el 6 de diciembre de 2026 sobre el repositorio del equipo, commit `d018b87a96acb51da9339a6c32a713383ff69082`.

## Hallazgo

RF-14 asigna el registro del pago al propietario. RF-30 exige mostrar el nombre completo y la habitación del arrendatario antes de confirmar y vincular el pago a su identificador único. Por ello, el caso y HU-AND-01 usan al Arrendador (propietario) como actor principal.

En el modelo editable existente, la asociación `e4` une `a2` (Estudiante arrendatario) con `uc8` (Registrar pago de arriendo). La revisión propone cambiar únicamente el origen de esa asociación a `a1` (Arrendador). El texto del informe que atribuye el registro de pagos al estudiante también debe ajustarse. Después hay que exportar de nuevo la figura PDF y PNG desde el mismo editable y comprobar sus relaciones.

La extensión Adjuntar comprobante de pago está respaldada por RF-15. Su actor en la redacción debe coincidir con el arrendador que realiza el registro. El estudiante es la persona a quien se atribuye el pago, sin que eso lo convierta en quien registra administrativamente la operación. Este caso no constituye un pago en línea ni una confirmación bancaria automática.

## Pendientes de acuerdo del equipo

- Confirmar la selección de las dos historias propuestas: pago y reporte de daño.
- Revisar y aplicar la corrección del actor en el diagrama original y sus dos exportaciones. El aporte individual no altera el editable de Gilmar.
- Validar las reglas de pagos parciales, excedentes y duplicados, sin atribuirles decisiones no documentadas.

El informe de integración de prueba conserva el diagrama original y declara el hallazgo. La compilación exitosa no acredita que ese ajuste UML ya se haya realizado o aprobado.
