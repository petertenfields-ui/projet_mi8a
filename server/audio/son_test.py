import sounddevice as sd
from .analyse import analyse_audio


def get_usb_mic_config():
    '''Récupère l'index et la fréquence du micro USB (ou défaut)'''
    devices =sd.query_devices()
    
    # on cherche le micro usb dans la liste  des periferiques
    for idx, dev in enumerate(devices):

        if dev["max_input_channels"] > 0 and "USB" in dev["name"]:
            
            #on prend sa frequence par defaut sinon ca plante, jsppk
            native_rate = int(dev["default_samplerate"])
            print(f"Micro USB trouvé : [{idx}] {dev['name']} ({native_rate} Hz)")
            return idx, native_rate
            
            
    # si on trouve pas le micro, on prend le defaut
    default_dev = sd.query_devices(kind="input")
    native_rate = int(default_dev["default_samplerate"])

    print(f"mic default : {default_dev['name']} ({native_rate} Hz)")
    
    return None, native_rate

