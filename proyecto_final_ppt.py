# Proyecto Integrador: Juego Interactivo Piedra, Papel o Tijera
# Estudiante: Jordy Said Juiña Espinosa
# Asignatura: Logica de Programacion (Integracion Unidades 1 a 4)

import random


# Funcion 1: Genera la jugada aleatoria de la computadora (Unidad 4)
def generar_jugada_pc():
  opciones = ["piedra", "papel", "tijera"]
  return random.choice(opciones)


# Funcion 2: Evalua las reglas del juego usando conectores logicos (Unidad 3 y 4)
def determinar_ganador(usuario, pc):
  if usuario == pc:
    return "empate"
  elif (
      (usuario == "piedra" and pc == "tijera")
      or (usuario == "papel" and pc == "piedra")
      or (usuario == "tijera" and pc == "papel")
  ):
    return "usuario"
  else:
    return "pc"


# Funcion 3: Calcula y muestra el resumen estadistico al finalizar (Unidad 4)
def mostrar_resumen(usuario_pts, pc_pts, empates_pts):
  print("\n========================================")
  print("RESUMEN FINAL DE LA PARTIDA")
  print(
      "Marcador -> Usuario:",
      usuario_pts,
      "| Computadora:",
      pc_pts,
      "| Empates:",
      empates_pts,
  )

  total = usuario_pts + pc_pts + empates_pts
  if total > 0:
    efectividad = round((usuario_pts / total) * 100, 1)
    print("Efectividad de victorias:", efectividad, "%")

  if usuario_pts > pc_pts:
    print("Veredicto global: Ganaste la sesion.")
  elif pc_pts > usuario_pts:
    print("Veredicto global: Gano la computadora.")
  else:
    print("Veredicto global: Empate global.")
  print("========================================")


# Funcion principal que coordina el flujo del programa
def iniciar_juego():
  print("========================================")
  print("   JUEGO PIEDRA, PAPEL O TIJERA (U1-U4) ")
  print("========================================")

  ronda = 1
  puntos_usuario = 0
  puntos_pc = 0
  empates = 0

  while True:
    print("\n--- Ronda", ronda, "---")
    jugada = (
        input("Elige (piedra, papel, tijera) o escribe 'salir': ")
        .lower()
        .strip()
    )

    if jugada == "salir":
      mostrar_resumen(puntos_usuario, puntos_pc, empates)
      break

    if jugada == "piedra" or jugada == "papel" or jugada == "tijera":
      jugada_pc = generar_jugada_pc()
      print("Tu eleccion:", jugada)
      print("Eleccion de la computadora:", jugada_pc)

      resultado = determinar_ganador(jugada, jugada_pc)

      if resultado == "empate":
        print("Resultado: Empate en esta ronda.")
        empates = empates + 1
      elif resultado == "usuario":
        print("Resultado: Ganaste la ronda.")
        puntos_usuario = puntos_usuario + 1
      else:
        print("Resultado: Perdiste la ronda.")
        puntos_pc = puntos_pc + 1

      print(
          "Puntaje actual -> Tu:",
          puntos_usuario,
          "| PC:",
          puntos_pc,
          "| Empates:",
          empates,
      )
      ronda = ronda + 1
    else:
      print("Opcion no valida. Por favor ingresa piedra, papel o tijera.")


# Ejecucion del sistema
iniciar_juego()
