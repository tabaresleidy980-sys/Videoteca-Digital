#videoteca
#Leidy Susana Arango Tabares
#Autoría propia

videoteca = [
    ["Shrek", 2001, 9.0, "Animación"],
    ["Beekeeper", 2024, 9.5, "Acción"],
    ["Buscando a nemo", 2003, 7.0, "Animación"],
    ["El transportador", 2002, 9.0, "Acción"],
    ["Coco", 2017, 7.5, "Animación"],
    ["Rápidos y furiosos 7", 2015, 8.0, "Acción"],
    ["Intensamente", 2015, 7.0, "Animación"]
]
def contar_peliculas(videoteca, calificación_minima, año_limite):
    contador = 0
    for pelicula in videoteca:
        if pelicula[2] >= calificación_minima and pelicula[1] >= año_limite:
            contador += 1
    return contador

calificación_minima = 8
año_limite = 2015

total = contar_peliculas(videoteca, calificación_minima, año_limite)
print("cantidad de peliculas que cumplen ambos criterios:",total)