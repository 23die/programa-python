"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación - Código 213022
Fase 5 - Evaluación Final POA
Estudiante: Diego Alejandro Rojas
Problema 5: Cálculo de horas semanales y clasificación
"""

UMBRAL_HORAS = 40

def calcular_total_horas(horas_semana):
    total = 0
    for hora in horas_semana:
        total += hora
    return total

def clasificar_jornada(total_horas):
    if total_horas > UMBRAL_HORAS:
        return "Sobretiempo"
    else:
        return "Horario estándar"

def mostrar_informe(recursos):
    print("=" * 65)
    print("   INFORME DE HORAS SEMANALES Y CLASIFICACIÓN DE JORNADA")
    print("=" * 65)
    print(f"{'Recurso':<20}{'Total Horas':<15}{'Clasificación':<20}")
    print("-" * 65)

    for fila in recursos:
        nombre = fila[0]
        horas_semana = fila[1:]
        total_horas = calcular_total_horas(horas_semana)
        clasificacion = clasificar_jornada(total_horas)
        print(f"{nombre:<20}{total_horas:<15}{clasificacion:<20}")
    print("=" * 65)

def main():
    recursos = [
        ["Ana Gómez",       8,  8,  8,  8, 10],
        ["Luis Martínez",   9,  9,  9,  9,  9],
        ["Carlos Pérez",    7,  8,  6,  8,  7],
        ["María Rodríguez", 10, 10,  9, 10,  8]
    ]
    mostrar_informe(recursos)

if __name__ == "__main__":
    main()