// Pegar en https://script.google.com (proyecto nuevo) y ejecutar crearKano().
function crearKano() {
  const f = FormApp.create('Evaluación Kano - Arriendos estudiantiles (Equipo CHR)');
  f.setDescription('Práctica académica ISR-401, UTEQ. Participación voluntaria y anónima. Tiempo: 4 minutos.');
  f.addMultipleChoiceItem().setTitle('¿Acepta participar voluntariamente?')
    .setChoiceValues(['Sí', 'No']).setRequired(true);
  f.addMultipleChoiceItem().setTitle('¿Cuál es su relación con los arriendos estudiantiles?')
    .setChoiceValues(['Estudiante arrendatario', 'Propietario o administrador', 'Estudiante que ha buscado arriendo', 'Otra']).setRequired(true);
  const op = ['Me gusta', 'Es lo que espero', 'Me da igual', 'Puedo tolerarlo', 'No me gusta'];
  const car = [
    ['ver qué habitaciones están disponibles con información actualizada'],
    ['consultar los pagos realizados, pendientes y su historial'],
    ['recibir recordatorios automáticos antes de la fecha de pago'],
    ['reportar daños con foto y ver el avance de la reparación'],
    ['recibir un aviso antes de que venza el contrato'],
    ['tener los avisos del arriendo en un canal propio, separado del chat']
  ];
  car.forEach((c, i) => {
    f.addMultipleChoiceItem().setTitle(`F${i+1}-F. Si el sistema PERMITE ${c[0]}, ¿cómo se siente?`).setChoiceValues(op).setRequired(true);
    f.addMultipleChoiceItem().setTitle(`F${i+1}-D. Si el sistema NO PERMITE ${c[0]}, ¿cómo se siente?`).setChoiceValues(op).setRequired(true);
  });
  Logger.log('Editar: ' + f.getEditUrl());
  Logger.log('Compartir: ' + f.getPublishedUrl());
}
