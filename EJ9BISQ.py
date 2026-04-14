# EJ9BISQ
# ejercicio final de operadores
# sistema de validación de estudiante para examen

nombre_estudiante = "Brandon Subuyuj"
promedio = 89
matricula_pagada = True
activo = True

#Datos institucionales
estudiante_registrado = nombre_estudiante
registro_oficial = nombre_estudiante
alumnos_autorizados = ["Emmanuel Pineda", "Luis Orizabal", "Andrea"]

#Validaciones
promedio_valido = promedio >= 75             # comparación
estado_valido = matricula_pagada and activo  # logicos
mismo_registro = estudiante_registrado is registro_oficial # identidad
autorizado = nombre_estudiante in alumnos_autorizados      # pertenencia

#Resultados
print("Promedio válido:", promedio_valido)
print("Estado de cuenta y activo:", estado_valido)
print("¿Es el mismo registro oficial?", mismo_registro)
print("¿Está en la lista de autorizados?", autorizado)

#Validación final combinada
puede_presentar_examen = promedio_valido and estado_valido and mismo_registro and autorizado
print("¿Puede presentar el examen final?", puede_presentar_examen)