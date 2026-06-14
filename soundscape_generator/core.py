import random
import time
import threading
import simpleaudio as sa
import numpy as np

class SoundscapeGenerator:
    def __init__(self, palette='nature', intensity=0.5, complexity=0.5):
        self.palette = palette
        self.intensity = intensity
        self.complexity = complexity
        self.is_running = False
        self.current_sound_thread = None
        self.stop_event = threading.Event()
        self.sample_rate = 44100
        self.base_frequency = 440.0

    def _generate_sine_wave(self, frequency, duration, amplitude):
        t = np.linspace(0, duration, int(self.sample_rate * duration), False)
        audio = amplitude * np.sin(2 * np.pi * frequency * t)
        audio = audio * (2**15 - 1) / np.max(np.abs(audio))
        return audio.astype(np.int16)

    def _get_sound_parameters(self):
        duration = random.uniform(0.5, 3.0) * (1 + self.complexity * 0.5)
        amplitude = random.uniform(0.1, 0.5) * self.intensity
        frequency = self.base_frequency

        if self.palette == 'nature':
            freq_variation = random.uniform(0.05, 0.3) * (1 + self.complexity)
            frequency *= (1 + freq_variation * random.choice([-1, 1]))
            duration *= random.uniform(0.8, 1.2)
        elif self.palette == 'abstract':
            freq_variation = random.uniform(0.1, 0.5) * (1 + self.complexity)
            frequency *= (1 + freq_variation * random.choice([-1, 1]))
            duration *= random.uniform(0.5, 1.5)
        elif self.palette == 'tech':
            freq_variation = random.uniform(0.2, 0.8) * (1 + self.complexity)
            frequency *= (1 + freq_variation * random.choice([-1, 1]))
            duration *= random.uniform(0.2, 1.0)
        else: # Default or unknown palette
            freq_variation = random.uniform(0.1, 0.4)
            frequency *= (1 + freq_variation * random.choice([-1, 1]))

        return frequency, duration, amplitude

    def _play_sound(self):
        while not self.stop_event.is_set():
            frequency, duration, amplitude = self._get_sound_parameters()
            audio_data = self._generate_sine_wave(frequency, duration, amplitude)
            
            try:
                play_obj = sa.play_buffer(audio_data, 1, 2, self.sample_rate)
                play_obj.wait_done()
            except Exception as e:
                print(f"Error playing sound: {e}")
                # Optionally break or handle error differently
                break

            # Control the rate of sound generation based on complexity and intensity
            sleep_time = duration * random.uniform(0.5, 1.5) * (1 - self.intensity) * (1 - self.complexity * 0.5)
            sleep_time = max(0.1, sleep_time) # Ensure a minimum sleep time
            
            if self.stop_event.wait(sleep_time):
                break

    def start(self):
        if not self.is_running:
            self.is_running = True
            self.stop_event.clear()
            self.current_sound_thread = threading.Thread(target=self._play_sound)
            self.current_sound_thread.start()
            print(f"Soundscape generator started with palette: {self.palette}, intensity: {self.intensity}, complexity: {self.complexity}")

    def stop(self):
        if self.is_running:
            self.is_running = False
            self.stop_event.set()
            if self.current_sound_thread:
                self.current_sound_thread.join()
            print("Soundscape generator stopped.")

    def update_parameters(self, palette=None, intensity=None, complexity=None):
        if palette is not None:
            self.palette = palette
        if intensity is not None:
            self.intensity = max(0.0, min(1.0, intensity))
        if complexity is not None:
            self.complexity = max(0.0, min(1.0, complexity))
        print(f"Parameters updated: palette={self.palette}, intensity={self.intensity}, complexity={self.complexity}")
