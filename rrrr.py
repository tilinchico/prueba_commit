def calcular_promedio(n1,n2,n3):
    promedio = (n1 + n2 + n3)/3
    return promedio

def estado_estudiante(promedio):
    if promedio >= 4.0:
        return "aprobado"
    else:
        return "reprobado"

nota1 = float (input("ingrese la primera nota: "))
nota2 = float(input("ingrese la segunda nota:"))
nota3 = float(input("ingrese la tercera nota: "))

promedio = calcular_promedio(nota1, nota2, nota3)
estado = estado_estudiante(promedio)

print("promedio: ", round(promedio, 1))
print("estado final: ", estado)