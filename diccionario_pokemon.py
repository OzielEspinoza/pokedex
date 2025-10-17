
pokedex = []


def agregar_pokemon():
	nombre = input("Nombre: ").strip()
	tipo = input("Tipo: ").strip()
	while True:
		ps_str = input("PS (puntos de salud): ").strip()
		if not ps_str:
			print("PS no puede estar vacío. Intenta de nuevo.")
			continue
		try:
			ps = int(ps_str)
			if ps < 0:
				print("PS debe ser un número no negativo.")
				continue
			break
		except ValueError:
			print("PS debe ser un número entero. Intenta de nuevo.")
	pokemon = {"nombre": nombre, "tipo": tipo, "ps": ps}
	pokedex.append(pokemon)
	print(f"Pokémon '{nombre}' agregado correctamente.\n")


def ver_pokemones():
	if not pokedex:
		print("No hay pokémon en la lista.\n")
		return
	print("Listado de pokémones:")
	for idx, p in enumerate(pokedex, start=1):
		print(f"{idx}. Nombre: {p['nombre']}, Tipo: {p['tipo']}, PS: {p['ps']}")
	print()


def eliminar_pokemon():
	if not pokedex:
		print("No hay pokémon para eliminar.\n")
		return
	ver_pokemones()
	opcion = input("Ingrese el número o el nombre del pokémon a eliminar: ").strip()
	if not opcion:
		print("Entrada vacía. Operación cancelada.\n")
		return
	try:
		idx = int(opcion)
		if 1 <= idx <= len(pokedex):
			eliminado = pokedex.pop(idx - 1)
			print(f"Pokémon '{eliminado['nombre']}' eliminado.\n")
			return
		else:
			print("Índice fuera de rango.")
	except ValueError:
		nombre_buscar = opcion.lower()
		for i, p in enumerate(pokedex):
			if p['nombre'].lower() == nombre_buscar:
				eliminado = pokedex.pop(i)
				print(f"Pokémon '{eliminado['nombre']}' eliminado.\n")
				return
		print("No se encontró ningún pokémon con ese nombre.")


def _mostrar_menu():
	print("==Pokédex==")
	print("1. Agregar pokémon")
	print("2. Ver pokemones")
	print("3. Eliminar pokémon")
	print("4. Salir")


def main():
	while True:
		_mostrar_menu()
		opcion = input("Seleccione una opción (1-4): ").strip()
		if opcion == '1':
			agregar_pokemon()
		elif opcion == '2':
			ver_pokemones()
		elif opcion == '3':
			eliminar_pokemon()
		elif opcion == '4':
			print("Saliendo. ¡Hasta luego!")
			break
		else:
			print("Opción no válida. Intenta de nuevo.\n")


if __name__ == '__main__':
	main()

