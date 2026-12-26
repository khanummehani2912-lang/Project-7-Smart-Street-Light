from machine import Pin
from time import sleep

# LDR sensor module
ldr = Pin(34, Pin.IN)

# Four street light LEDs
led1 = Pin(18, Pin.OUT)
led2 = Pin(19, Pin.OUT)
led3 = Pin(21, Pin.OUT)
led4 = Pin(22, Pin.OUT)

print("SMART STREET LIGHT SYSTEM STARTED")

while True:

    # Read LDR sensor
    sensor_value = ldr.value()

    print("LDR Value:", sensor_value)

    # Darkness detected
    if sensor_value == 1:

        led1.on()
        led2.on()
        led3.on()
        led4.on()

        print("DARKNESS DETECTED")
        print("ALL STREET LIGHTS ON")

    # Daylight detected
    else:

        led1.off()
        led2.off()
        led3.off()
        led4.off()

        print("DAYLIGHT DETECTED")
        print("ALL STREET LIGHTS OFF")

    sleep(1)
