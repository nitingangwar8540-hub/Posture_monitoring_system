import serial
import time

# -----------------------------
# SERIAL CONNECTION
# -----------------------------

try:

    esp32 = serial.Serial(
        'COM5',
        9600,
        timeout=1
    )

    time.sleep(2)

    SERIAL_CONNECTED = True

    print("ESP32 Connected")

except Exception as e:

    SERIAL_CONNECTED = False

    print("ESP32 Connection Failed")
    print(e)

# -----------------------------
# SEND ALERT
# -----------------------------

last_message = ""

def send_alert(message):

    global last_message

    if SERIAL_CONNECTED:

        # Prevent duplicate spam
        if message != last_message:

            esp32.write(
                f"{message}\n".encode()
            )

            esp32.flush()

            print("Sent:", message)

            last_message = message