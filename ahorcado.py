import random                                                                   # Importar biblioteca

    #Definir Variables

palabras = ["comida","amor","calor","gato","uva"]                               # Lista de palabras
entero = int(random.randint(0,len(palabras)))                                   # Conseguir un numero random
palabra_jugar = palabras[entero]                                                # Escoje una palabra aleatoriamente de la lista
palabra_jugar_Deletrada = list(palabra_jugar)                                   # Tranformar la palabra escojida en una lista
longitud_palabra_jugar = int(len(palabra_jugar))                                # Obtener el tamaño de la palabra escojida
palabra_oculta = list("*" * longitud_palabra_jugar)                             # Nueva lista realizada a base de *

oportunidades_cuerpo = 0                                                        # Cuantas errores se tiene antes de perder

print("Iniciar Juego de Orcado")

while oportunidades_cuerpo <= 6:                                                # Loop mientras no se pierda 6 vezes
    print(f"La palabra oculta es: {palabra_oculta}" )                           # Lo imprime en formato [*, *, *]
    respuesta = input("Ingrese una letra: ")                                    # Pide una letra para que el jugador tenga que adivinar
    if respuesta in palabra_jugar:                                              # Si la letra se encuentra
        print("SI se encuentra esta letra")
        posicion = palabra_jugar.index(respuesta)                               # Busca la pocision de la letra dentro de la palabra a jugar
        palabra_oculta[posicion] = palabra_jugar[posicion]                      # Remplaza la letra dentro de la palabra oculta, en formato [u, *, *]

        if palabra_oculta == list(palabra_jugar):                               # Busca que el jugador tenga adivinado todas las palabras
            print(f"la palabra {palabra_jugar} fue descubierta")                # Victoria
            break

    else:                                                                       # Si la letra NO se encuentra
        print("NO se encuentra esta letra, Intentalo de nuevo")
        oportunidades_cuerpo += 1                                               # Cuenta que perdió una vez
        
if oportunidades_cuerpo <= 6:                                                   # Mensajes de Victoria
    print(f"Victoria, la palabra era {palabra_jugar}")
else:
    print(f"Derrota, la palabra era {palabra_jugar}")