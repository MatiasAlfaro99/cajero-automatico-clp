from cajero import CajeroAutomatico
import time

def mostrar_menu():
    print("\n" + "="*30)
    print(" CAJERO AUTOMÁTICO CHILENO ")
    print("="*30)
    print("1. Consultar Saldo")
    print("2. Retirar Dinero")
    print("3. Salir")
    print("="*30)

def main():
    # 1. Configuración Inicial (Simulamos que llega el camión de valores)
    carga_inicial = {
        20000: 5,  # 100.000
        10000: 5,  # 50.000
        5000: 10,  # 50.000
        2000: 10,  # 20.000
        1000: 20,  # 20.000
        500: 20    # 10.000
    }
    # Total disponible: $250.000
    mi_cajero = CajeroAutomatico(carga_inicial)

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            saldo = mi_cajero.consultar_saldo()
            print(f"\n[INFO] Su saldo actual es: ${saldo}")

        elif opcion == "2":
            try:
                monto_str = input("\nIngrese monto a retirar: $")
                monto = int(monto_str)

                # Intentamos hacer el retiro
                print("Procesando...")
                time.sleep(1) # Pequeña pausa dramática
                
                billetes = mi_cajero.retirar_dinero(monto)
                
                print("\n¡Retiro Exitoso! Por favor retire su dinero:")
                for denom, cant in billetes.items():
                    print(f" -> {cant} billete(s) de ${denom}")
            
            except ValueError as e:
                # Aquí atrapamos los errores que lanzamos en la clase (Fondos insuficientes, etc)
                print(f"\n[ERROR] {e}")
            except Exception as e:
                # Por si el usuario mete letras en vez de números
                print(f"\n[ERROR] Entrada inválida. Intente nuevamente.")

        elif opcion == "3":
            print("\nGracias por preferir nuestro banco. ¡Hasta luego!")
            break
        
        else:
            print("\nOpción no válida.")

if __name__ == "__main__":
    main()
