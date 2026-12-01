import numpy as np
import time
import matplotlib.pyplot as plt
CHUNK = 1028
RATE = 44100
FREQUENCY = 440.0

def microphone_sim():
    sample_index = 0
    print("something")
    while True:
        print("here?")
        t = (sample_index + np.arange(CHUNK)) / RATE
        samples = (0.5 * np.sin(2*np.pi*FREQUENCY*t))
        samples = (samples * 32767).astype(np.int16)
        yield samples.tobytes()
        sample_index += CHUNK
        time.sleep(CHUNK/RATE)
def process_mic(data):
    samples = np.frombuffer(data, dtype = np.int16)
    spectrum = np.fft.fft(samples)
    frequencies = np.fft.fftfreq(len(samples), d = 1.0 / 44100)
    print(spectrum)
    
    spectrum = spectrum.astype(np.float32) / 44100.0

    print(spectrum[len(spectrum)//2 - 200:len(spectrum) - 1])
    # Plot the frequency spectrum
    plt.plot(frequencies, np.abs(spectrum))
    plt.xlabel('Frequency (Hz)')
    plt.ylabel('Magnitude')
    plt.show()
for audio_data in microphone_sim():
    process_mic(audio_data)