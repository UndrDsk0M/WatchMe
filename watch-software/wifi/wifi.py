import network
import json
import urequests

def do_connect(ssid:str="abc", psk:str="12345678"):
    """A function to make the connection via wifi"""
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect(ssid, psk)


    print(wlan.isconnected())
    print(wlan.status())

    wait = 10
    while wait > 0:
        if wlan.status() < 0 or wlan.status() >= 3:
            break
        wait -= 1
        print('waiting for connection...')
        time.sleep(1)
    
    if wlan.status() != 3:
        raise RuntimeError('wifi connection failed')
    else:
        print('connected')
        print('IP: ', wlan.ifconfig()[0])


def test():
    x = urequests.get("https://google.com")
    print(x.content)
    
test()