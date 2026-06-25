from machine import Pin
import bluetooth
from ble_simple_peripheral import BLESimplePeripheral

def turn_bluetooth():
    # Create a Bluetooth Low Energy (BLE) object
    ble = bluetooth.BLE()
    # Create an instance of the BLESimplePeripheral class with the BLE object
    sp = BLESimplePeripheral(ble,"mywatch")

    def on_rx(data):
        decoded_data = data.decode('utf-8').rstrip('\r\n')
        print(decoded_data)


    while True:
        if sp.is_connected():  # Check if a BLE connection is established
            sp.on_write(on_rx)  # Set the callback function for data reception



turn_bluetooth()

