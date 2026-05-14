#Codigo fuente: autoria propia 
# Yelaine Isabel Horta De Alba
# Grupo 213022_12
# Fundamentos de Programación
# Matriz de recursos y horas trabajadas
recursos = [
    ["Ana García", 8, 8, 9, 8, 8],
    ["Luis Pérez", 10, 9, 8, 9, 10],
    ["Marta López", 7, 8, 7, 8, 7],
    ["Carlos Ruiz", 9, 9, 9, 9, 9]
]

# Función para calcular horas y clasificar jornada
def calcular_horas(horas):
    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total, clasificacion

# Generación del informe
print("===== INFORME SEMANAL DE HORAS =====")

for recurso in recursos:
    nombre = recurso[0]
    horas = recurso[1:]

    total_horas, clasificacion = calcular_horas(horas)

    print(f"\nRecurso: {nombre}")
    print(f"Total de horas trabajadas: {total_horas}")
    print(f"Clasificación: {clasificacion}")
