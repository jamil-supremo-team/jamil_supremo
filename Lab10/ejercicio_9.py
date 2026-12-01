import os
import time
import serial

PUERTOS = ["/dev/ttyACM0", "/dev/serial0", "/dev/ttyUSB0", "/dev/ttyAMA0"]
BAUDRATE = 115200

# Predicciones esperadas 
# x_test[1] -> 2, x_test[12] -> 9, x_test[200] -> 3
PREDICCIONES_EJ8 = [
    ("x_test[1]", 2),
    ("x_test[12]", 9),
    ("x_test[200]", 3),
]


def buscar_puerto():
    for puerto in PUERTOS:
        if os.path.exists(puerto):
            return puerto
    return None


def enviar_digito(ser, digito):
    mensaje = f"PRED:{digito}\n".encode("utf-8")
    ser.write(mensaje)
    ser.flush()
    print(f"Enviado a Tiva -> PRED:{digito}")


def main():
    puerto = buscar_puerto()
    if not puerto:
        print("No se encontro puerto serial conectado. Revisa el cable con: ls /dev/tty*")
        return

    print(f"Conectado a {puerto} ({BAUDRATE} baudios)")
    with serial.Serial(puerto, BAUDRATE, timeout=1) as ser:
        time.sleep(2)

        for muestra, digito in PREDICCIONES_EJ8:
            print(f"Muestra {muestra} -> digito {digito}")
            enviar_digito(ser, digito)
            time.sleep(4)

        print("Escribe un digito (2, 9, 3) o 'salir':")
        while True:
            texto = input("> ").strip().lower()
            if texto in ("salir", "exit", "q"):
                enviar_digito(ser, 3)
                break
            if texto.isdigit():
                enviar_digito(ser, int(texto))


if __name__ == "__main__":
    main()