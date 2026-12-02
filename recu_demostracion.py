# Pregunta elegida: "Respecto a los diccionarios en Python"

# A.	Permiten almacenar información mediante pares clave-valor. 
paciente = {"dni": "39110267", "nombre": "Braian Torres", "obra_social": "OMINT"}
print("Paciente:", paciente)

# B.	Las claves deben ser únicas. 
# Utilizo ejemplo utilizado anteriormente
pacientes = {}
pacientes["123"] = "Juan"
pacientes["123"] = "Pedro"
print(pacientes)        # {'123': 'Pedro'}
print(len(pacientes))   # 1 -> no hay dos registros

# C.      Un diccionario puede contener listas u otros diccionarios como valores 
pacientes = {
    "39110267": {"nombre": "Braian Torres", "obra_social": "OMINT", "turnos": ["20/11 09:00"]},     
    "39775332": {"nombre": "Ludmila Bogado", "obra_social": "OSDE", "turnos": ["10/12 09:00", "17/12 10:30"]},
}
print("Turnos de Ludmila:", pacientes["39775332"]["turnos"])
print("Obra social de Brian:", pacientes["39110267"]["obra_social"])

#en este caso fecha y hora de los turnos puedo contener como listas

# D.     Es posible acceder a un elemento utilizando su clave.
print("Nombre:", paciente["nombre"])
print("Nombre:", pacientes["39775332"]["nombre"])


# E.      Dos claves iguales almacenarán dos registros diferentes (FALSO)
# Un ejemplo es el utilizado en el punto B 
# Utilizo otro ejemplo sencillo utilizando la misma clave dni

alumno = {"dni": "39110267", "dni": "39110267"}
print("cantidad de alumnos:", len(alumno))             # cantidad de alumnos: 1


# F.      Son adecuados para representar entidades como productos, pacientes o alumnos.

# Ejemplo 1: un paciente con cada atributo correspondiente.
print(f"Obra social de {paciente['nombre']}: {paciente["obra_social"]}")

# Ejemplo 2: un producto
producto = {"codigo": "554", "nombre": "Azucar", "precio": 1500, "stock": 4}
print(f"Valor en stock de {producto['nombre']}: ${producto['precio'] * producto['stock']}")
print(f"Cantidad de stock de {producto['nombre']} es {producto['stock']}")

# Ejemplo 3: varios alumnos
curso = {
    1001: {"nombre": "Braian", "promedio": 8.5},
    1002: {"nombre": "Ludmila", "promedio": 6.0},
}
for legajo, datos_alumno in curso.items():
    print(f"Legajo {legajo}: {datos_alumno['nombre']} - Promedio {datos_alumno['promedio']}")