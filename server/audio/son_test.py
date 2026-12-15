import json
import numpy as np
import sounddevice as sd
from audio.analyse import analyse_audio

# les reglages de base pour le son et lefichier
BLOCK_SIZE= 2048
OUTPUT_FILE = "audio_record.json"



def get_usb_mic_config():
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



# on recupere les infos du micro et on prepare la liste vide pour stocker les audio
usb_device_index, SAMPLE_RATE = get_usb_mic_config()
recorded_blocks = []


print("Enregistrement en cours... Appuie sur Ctrl+C pour arreter et sauvegarder.\n")

chunk_id = 0
# ecoute le micro en permanence
try:
    with sd.InputStream(device = usb_device_index, samplerate = SAMPLE_RATE, channels = 1, blocksize = BLOCK_SIZE) as stream:
        with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
            while True:
                indata, _ = stream.read(BLOCK_SIZE)
                
                # on garde une copie du bloc sinon ca s'ecrase a chaque tour
                audio = indata[:, 0].copy()

                features = analyse_audio(audio)
                chunk = {
                    "chunk_id":chunk_id,
                    "smp_rate": SAMPLE_RATE,
                    "samples":features
                }
                file.write(json.dumps(chunk) + "\n")
                file.flush()
                chunk_id+=1


#ctrl+c coupe et passe a la sauvegarde
except KeyboardInterrupt: print("\n enregistrement.")#/n pour passer a la ligne a chaque print
