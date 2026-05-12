import logging
from abc import ABC, abstractmethod

# ==========================================================
# 1. CONFIGURACIÓN DE LOGS
# ==========================================================
logging.basicConfig(
    filename='software_fj.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)

# ==========================================================
# 2. EXCEPCIONES PERSONALIZADAS
# ==========================================================
class SoftwareFJException(Exception):
    pass

class ReservaInvalidaError(SoftwareFJException):
    pass

class DatosClienteError(SoftwareFJException):
    pass

# ==========================================================
# 3. CLASES (Abstracción, Herencia y Polimorfismo)
# ==========================================================
class Servicio(ABC):
    def __init__(self, nombre, precio_base):
        self.nombre = nombre
        self.precio_base = precio_base

    @abstractmethod
    def calcular_costo(self, cantidad):
        pass

class ReservaSalas(Servicio):
    def calcular_costo(self, horas):
        return self.precio_base * horas

class AlquilerEquipos(Servicio):
    def calcular_costo(self, dias):
        return (self.precio_base * dias) + 50 # +50 de seguro fijo

class AsesoriaEspecializada(Servicio):
    def calcular_costo(self, sesiones):
        return self.precio_base * sesiones

class Cliente:
    def __init__(self, nombre, email):
        if "@" not in email:
            raise DatosClienteError(f"Email '{email}' no es válido.")
        if not nombre.strip():
            raise DatosClienteError("El nombre no puede estar vacío.")
        self.nombre = nombre
        self.email = email

# ==========================================================
# 4. LÓGICA DE INTERACCIÓN
# ==========================================================
def mostrar_menu_servicios(servicios):
    print("\nServicios Disponibles en Software FJ:")
    for i, s in enumerate(servicios, 1):
        print(f"{i}. {s.nombre} (Precio base: ${s.precio_base})")
    
    opcion = input("\nSeleccione el número del servicio: ")
    try:
        index = int(opcion) - 1
        return servicios[index]
    except (ValueError, IndexError):
        raise ReservaInvalidaError("Selección de servicio no válida.")

def ejecutar_sistema_interactivo():
    # Catálogo fijo de servicios
    catalogo = [
        ReservaSalas("Reserva de Sala de Juntas", 100),
        AlquilerEquipos("Alquiler de Laptop/Proyector", 40),
        AsesoriaEspecializada("Asesoría Técnica Senior", 200)
    ]

    print("================================================")
    print("      BIENVENIDO AL SISTEMA SOFTWARE FJ")
    print("================================================")

    while True:
        try:
            print("\n--- NUEVA RESERVA ---")
            
            # Ingreso de datos del Cliente
            nombre = input("Nombre del cliente: ")
            correo = input("Correo electrónico: ")
            cliente = Cliente(nombre, correo)

            # Selección del Servicio
            servicio_elegido = mostrar_menu_servicios(catalogo)

            # Ingreso de cantidad (horas/días/sesiones)
            unidades = input(f"Ingrese cantidad (Horas/Días/Sesiones) para '{servicio_elegido.nombre}': ")
            if not unidades.isdigit():
                raise ReservaInvalidaError("La cantidad debe ser un número entero.")
            
            cantidad = int(unidades)
            if cantidad <= 0:
                raise ReservaInvalidaError("La cantidad debe ser mayor a cero.")

            # Procesamiento y cálculo
            total = servicio_elegido.calcular_costo(cantidad)
            
            print("\n" + "√" * 40)
            print(f"¡RESERVA EXITOSA PARA {cliente.nombre.upper()}!")
            print(f"Servicio: {servicio_elegido.nombre}")
            print(f"Total a pagar: ${total}")
            print("√" * 40)
            
            logging.info(f"Reserva Exitosa: {cliente.nombre} - {servicio_elegido.nombre} - Total: ${total}")

        except (DatosClienteError, ReservaInvalidaError) as e:
            print(f"\n[ERROR DE VALIDACIÓN]: {e}")
            logging.error(f"Error de usuario: {e}")
        except Exception as e:
            print(f"\n[ERROR CRÍTICO]: Ha ocurrido un problema inesperado.")
            logging.critical(f"Fallo del sistema: {e}")
        
        # Opción para continuar o salir
        continuar = input("\n¿Desea realizar otra operación? (s/n): ").lower()
        if continuar != 's':
            print("\nGracias por usar Software FJ. Saliendo del sistema...")
            break

if __name__ == "__main__":
    ejecutar_sistema_interactivo()