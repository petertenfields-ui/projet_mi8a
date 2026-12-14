# ANALYSE DE L'AUDIO
import numpy as np
import math


def analyse_audio(samples, sample_size=44100):

    # Convert raw bytes to array of int16
    #audio_data = np.frombuffer(samples, dtype=np.int16)
    normalized_data = np.array(samples, dtype = np.float32)
    normalized_data[np.abs(normalized_data) < 0.02] = 1e-6 #Mise en place de seuil pour ignorer les sons intempestifs
    # Time_domain features
    amplitude = np.sqrt(np.mean(normalized_data**2))
    amplitude_db = 20*math.log10(amplitude)

    # the extremeness of the peaks in the waveform
    peak = np.max(np.abs(normalized_data))
    crest = peak/(amplitude + 1e-10)

    # number of times the signal crosses zero
    zcr = np.mean(normalized_data[:-1]*normalized_data[1:] < 0)

    # Frequency

    windowed = normalized_data * np.hanning(len(normalized_data))
    spectrum = np.abs(np.fft.rfft(windowed))

    frequencies = np.fft.rfftfreq(len(normalized_data), d=1.0/sample_size)
    power = spectrum**2
    
    # quantify the ratio of the energies of the lower frequencies to that of the higher frequencies
    def band_power(low, high):
        mask = ((frequencies >= low) & (frequencies <= high))
        return float(np.sum(power[mask]))

    bass = band_power(20, 250)
    mid = band_power(250, 4000)
    treble = band_power(4000, 20000)
    total = bass+mid+treble + 1e-10

    # quantifies information about the center of mass or the average frequency of a signal’s spectrum in a given time frame
    centroid = np.sum(spectrum * frequencies)/(np.sum(spectrum) + 1e-10)
    # Spectral flatness: how close the audio is to a pure tone (opposed to noise-like)
    non_zero_spectrum = spectrum + 1e-10
    flatness = (np.exp(np.mean(np.log(non_zero_spectrum)))) / \
        (np.mean(non_zero_spectrum))

    return {
        "amplitude": float(amplitude),
        "crest": float(crest),
        "zcr": float(zcr),
        "bass": float(bass/total),
        "mid": float(mid/total),
        "treble": float(treble/total),
        "centroid": float(centroid),
        "flatness": float(flatness)
    }
