import serial
import time


class SerialController:
    def __init__(self, port='COM3', baudrate=9600):
        try:
            self.serial_connection = serial.Serial(
                port,
                baudrate,
                timeout=1
            )

            time.sleep(2)

            print("[INFO] Serial communication established")

        except Exception as e:
            print(f"[ERROR] Unable to connect to Arduino: {e}")
            self.serial_connection = None

    def send_command(self, command):
        if self.serial_connection:
            try:
                self.serial_connection.write(f"{command}\n".encode())
                print(f"[SERIAL] Sent command: {command}")

            except Exception as e:
                print(f"[ERROR] Failed to send command: {e}")

    def close(self):
        if self.serial_connection:
            self.serial_connection.close()