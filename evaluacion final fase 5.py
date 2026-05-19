def procesar_horas_semanales(registro_horas, umbral=40):
    """
    Calcula el total de horas semanales y clasifica la jornada.
    """
    resultados = []
    
    for fila in registro_horas:
        nombre = fila[0]
        # Sumar las horas del lunes (índice 1) al viernes (índice 5)
        horas_semanales = sum(fila[1:6])
        
        # Aplicar lógica de negocio
        if horas_semanales > umbral:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario Estándar o Inferior"
            
        resultados.append({
            "nombre": nombre,
            "total_horas": horas_semanales,
            "clasificacion": clasificacion
        })
        
    return resultados

# Matriz: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
matriz_horas = [
    ["Ana", 8, 8, 8, 8, 8],      # Total: 40
    ["Carlos", 10, 10, 8, 8, 10], # Total: 46 (Sobretiempo)
    ["Beatriz", 6, 6, 7, 6, 6],   # Total: 31 (Horario estándar o inferior)
    ["Daniel", 9, 9, 9, 9, 9]     # Total: 45 (Sobretiempo)
]

# Ejecutar el módulo de cálculo
reporte = procesar_horas_semanales(matriz_horas)

# Salida: Imprimir resultados
print("--- REPORTE DE HORAS SEMANALES ---")
for recurso in reporte:
    print(f"Recurso: {recurso['nombre']} | Total Horas: {recurso['total_horas']} | Clasificación: {recurso['clasificacion']}")
