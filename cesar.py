ALFABETO_LONGITUD = 26

def normalizar_llave(k: int) -> int:
    return ((k % ALFABETO_LONGITUD) + ALFABETO_LONGITUD) % ALFABETO_LONGITUD

def es_letra_ascii(c: str) -> bool:
    return ('a' <= c <= 'z') or ('A' <= c <= 'Z')

def cifrar(texto: str, k: int) -> str:
    k = normalizar_llave(k)
    resultado = []

    for caracter in texto:
        if es_letra_ascii(caracter):
            base = ord('A') if caracter.isupper() else ord('a')
            posicion = ord(caracter) - base
            desplazada = (posicion + k) % ALFABETO_LONGITUD
            resultado.append(chr(base + desplazada))
        else:
            resultado.append(caracter)

    return "".join(resultado)


def descifrar(texto: str, k: int) -> str:
    return cifrar(texto, -k)


def fuerza_bruta(texto: str) -> None:
    print("\n--- ATAQUE POR FUERZA BRUTA (25 llaves posibles) ---")
    for k in range(1, ALFABETO_LONGITUD):
        print(f"  [Llave {k:2d}] {descifrar(texto, k)}")
    print("--- Fin del ataque ---")


def pedir_llave() -> int:
    while True:
        entrada = input("Ingrese la llave numerica: ").strip()
        try:
            llave = int(entrada)
        except ValueError:
            print("[!] Error: la llave debe ser un numero entero. Intente de nuevo.")
            continue

        if normalizar_llave(llave) == 0:
            print("[!] Advertencia: una llave igual a 0 no modifica el texto.")
        return llave


def mostrar_menu() -> None:
    print("\n" + "=" * 50)
    print("        CIFRADO CESAR - SI3006 CIBERSEGURIDAD")
    print("=" * 50)
    print("  1. Cifrar un mensaje")
    print("  2. Descifrar un mensaje")
    print("  3. Romper un mensaje por fuerza bruta")
    print("  4. Salir")
    print("=" * 50)


def menu() -> None:
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion (1-4): ").strip()

        if opcion == "1":
            texto = input("Ingrese el texto a cifrar: ")
            llave = pedir_llave()
            print(f"\n[+] Llave efectiva: {normalizar_llave(llave)}")
            print(f"[+] Texto cifrado : {cifrar(texto, llave)}")

        elif opcion == "2":
            texto = input("Ingrese el texto a descifrar: ")
            llave = pedir_llave()
            print(f"\n[+] Llave efectiva : {normalizar_llave(llave)}")
            print(f"[+] Texto descifrado: {descifrar(texto, llave)}")

        elif opcion == "3":
            texto = input("Ingrese el texto cifrado: ")
            fuerza_bruta(texto)

        elif opcion == "4":
            print("\nSaliendo del programa. Hasta pronto.\n")
            break

        else:
            print("[!] Opcion invalida. Seleccione un numero entre 1 y 4.")


if __name__ == "__main__":
    menu()