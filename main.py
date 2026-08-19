meme_dict = {
    "cringe": "Algo excepcionalmente raro o embarazoso",
    "lol": "Una respuesta común a algo gracioso",
    "goat": "El mejor de todos los tiempos",
    "rizz": "Habilidad o encanto para atraer o impresionar a alguien",
    "npc": "Persona que actúa de forma muy predecible o como si fuera un personaje de videojuego"
}
word = input("Escribe una palabra que no entiendas:")

if word.lower() in meme_dict.keys():
    # ¿Qué debemos hacer si se encuentra la palabra?
    print("La respuesta a tu palabra es:",    meme_dict[word.lower()])
else:
    # ¿Qué hacer si no se encuentra la palabra?
    print("Palabra no encontrada")
