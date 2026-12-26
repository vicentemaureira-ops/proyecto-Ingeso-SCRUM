## Requisitos funcionales
RF-01: Leer el ID de la credencial cuando se acerca al sensor.
RF-02: Mostrar "Credencial no válida" cuando falle la lectura, o cuando la credencial no esté registrada en el sistema.
RF-03: Asociar una credencial nueva a un nombre completo, un cargo y un correo.
RF-04: Rechazar una credencial que ya esté asociada a alguien.
RF-05: Enviar un correo de confirmación cuando se registre una entrada o salida.
RF-06: Guardar la fecha y hora cuando se lea una credencial registrada.
RF-07: Permitir buscar registros por año, mes y día.
RF-08: Mostrar los registros del día ordenados por hora, con nombre completo, cargo, correo y hora exacta.
RF-09: Filtrar los registros por académico, profesor por hora o ayudante.
RF-10: Habilitar la lista de materiales solo después de leer una credencial registrada.
RF-11: Asociar el material elegido a esa persona, con fecha y hora.
RF-12: Registrar la devolución del material.
RF-13: Mostrar los registros de una persona en el año seleccionado cuando el encargado la busque por nombre.
RF-14: Cancelar el ingreso de una credencial nueva cuando pasen 10 segundos sin detectar ninguna. 

## Requisitos No funcionales
RNF-01 Usabilidad: el encargado puede agregar una credencial en menos de 2 minutos, sin ayuda.
RNF-02 Rendimiento: el resultado aparece en menos de 2 segundos tras la lectura.
RNF-03 Fiabilidad: si falla el correo, el acceso queda guardado igual.
RNF-04 Persistencia: los datos se conservan al reiniciar el sistema.
RNF-05 Seguridad: las contraseñas y los datos personales no se suben a GitHub.
RNF-06 Mantenibilidad: el código sigue MVC y cada módulo tiene pruebas propias.
