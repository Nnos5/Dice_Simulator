#!/usr/bin/env python3
"""
Application de Simulation de Dé
Interface graphique moderne avec Tkinter
"""

import sys
import random
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np
import threading
import time
import os
import wave
import struct
import math

class DiceSimulator:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🎲 Simulateur de Dé")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')
        
        # Variables de simulation
        self.results = []
        self.simulation_running = False
        self.auto_timer = None
        self.animation_running = False
        
        # Configuration des faces de dés
        self.setup_dice_faces()
        
        # Configuration des sons
        self.setup_audio()
        
        # Configuration de l'interface
        self.setup_ui()
        
    def setup_dice_faces(self):
        """Configuration des faces de dés avec des caractères Unicode"""
        self.dice_faces = {
            1: "┌─────────┐\n│         │\n│    ●    │\n│         │\n└─────────┘",
            2: "┌─────────┐\n│  ●      │\n│         │\n│      ●  │\n└─────────┘",
            3: "┌─────────┐\n│  ●      │\n│    ●    │\n│      ●  │\n└─────────┘",
            4: "┌─────────┐\n│  ●   ●  │\n│         │\n│  ●   ●  │\n└─────────┘",
            5: "┌─────────┐\n│  ●   ●  │\n│    ●    │\n│  ●   ●  │\n└─────────┘",
            6: "┌─────────┐\n│  ●   ●  │\n│  ●   ●  │\n│  ●   ●  │\n└─────────┘"
        }
        
        # Faces alternatives plus simples pour l'animation
        self.simple_dice_faces = {
            1: "┌─────┐\n│  ●  │\n└─────┘",
            2: "┌─────┐\n│ ● ● │\n└─────┘",
            3: "┌─────┐\n│● ● ●│\n└─────┘",
            4: "┌─────┐\n│● ● ●│\n│● ● ●│\n└─────┘",
            5: "┌─────┐\n│● ● ●│\n│ ● ● │\n│● ● ●│\n└─────┘",
            6: "┌─────┐\n│● ● ●│\n│● ● ●│\n│● ● ●│\n└─────┘"
        }
        
    def setup_audio(self):
        """Configuration des effets sonores"""
        self.sound_enabled = True
        self.sound_volume = 0.5
        
        # Créer les sons programmatiquement
        self.create_sounds()
        
    def create_sounds(self):
        """Crée les sons programmatiquement"""
        self.sounds = {}
        
        # Son de lancer de dé (bruit de roulement)
        self.sounds['roll'] = self.generate_roll_sound()
        
        # Son de résultat (ding)
        self.sounds['result'] = self.generate_result_sound()
        
        # Son de victoire (pour les doubles, etc.)
        self.sounds['victory'] = self.generate_victory_sound()
        
    def generate_roll_sound(self):
        """Génère un son de roulement de dé"""
        sample_rate = 22050
        duration = 0.8
        samples = int(sample_rate * duration)
        
        # Créer un bruit blanc avec enveloppe décroissante
        sound_data = []
        for i in range(samples):
            # Bruit blanc
            noise = random.uniform(-1, 1)
            # Enveloppe décroissante
            envelope = math.exp(-i / (samples * 0.3))
            # Modulation de fréquence pour simuler le roulement
            freq_mod = 0.5 + 0.3 * math.sin(2 * math.pi * i / (samples / 4))
            sound_data.append(noise * envelope * freq_mod)
        
        return self.normalize_sound(sound_data)
        
    def generate_result_sound(self):
        """Génère un son de résultat (ding)"""
        sample_rate = 22050
        duration = 0.3
        samples = int(sample_rate * duration)
        
        sound_data = []
        for i in range(samples):
            # Fréquence principale (800 Hz)
            freq = 800
            # Harmoniques
            wave1 = math.sin(2 * math.pi * freq * i / sample_rate)
            wave2 = math.sin(2 * math.pi * freq * 1.5 * i / sample_rate) * 0.5
            wave3 = math.sin(2 * math.pi * freq * 2 * i / sample_rate) * 0.25
            
            # Enveloppe décroissante
            envelope = math.exp(-i / (samples * 0.2))
            sound_data.append((wave1 + wave2 + wave3) * envelope * 0.3)
        
        return self.normalize_sound(sound_data)
        
    def generate_victory_sound(self):
        """Génère un son de victoire (arpège montant)"""
        sample_rate = 22050
        duration = 0.6
        samples = int(sample_rate * duration)
        
        sound_data = []
        notes = [523.25, 659.25, 783.99, 1046.50]  # C, E, G, C (octave)
        
        for i in range(samples):
            # Déterminer quelle note jouer
            note_index = int(i / (samples / len(notes)))
            if note_index >= len(notes):
                note_index = len(notes) - 1
                
            freq = notes[note_index]
            wave = math.sin(2 * math.pi * freq * i / sample_rate)
            
            # Enveloppe pour chaque note
            note_start = note_index * samples // len(notes)
            note_end = (note_index + 1) * samples // len(notes)
            if note_start <= i <= note_end:
                envelope = math.exp(-(i - note_start) / ((note_end - note_start) * 0.3))
            else:
                envelope = 0
                
            sound_data.append(wave * envelope * 0.2)
        
        return self.normalize_sound(sound_data)
        
    def normalize_sound(self, sound_data):
        """Normalise les données audio"""
        max_val = max(abs(x) for x in sound_data)
        if max_val > 0:
            return [x / max_val for x in sound_data]
        return sound_data
        
    def play_sound(self, sound_name):
        """Joue un son"""
        if not self.sound_enabled_var.get() or sound_name not in self.sounds:
            return
            
        try:
            # Utiliser le système pour jouer le son
            self.play_sound_system(sound_name)
        except Exception as e:
            print(f"Erreur de lecture audio: {e}")
            
    def play_sound_system(self, sound_name):
        """Joue le son via le système"""
        sound_data = self.sounds[sound_name]
        volume = self.volume_var.get()
        
        # Appliquer le volume
        sound_data = [sample * volume for sample in sound_data]
        
        # Créer un fichier WAV temporaire
        temp_file = f"/tmp/dice_sound_{sound_name}_{random.randint(1000, 9999)}.wav"
        
        # Écrire le fichier WAV
        with wave.open(temp_file, 'w') as wav_file:
            wav_file.setnchannels(1)  # Mono
            wav_file.setsampwidth(2)  # 16 bits
            wav_file.setframerate(22050)
            
            # Convertir en bytes
            audio_bytes = []
            for sample in sound_data:
                # Convertir en 16-bit signed integer
                sample_int = int(sample * 32767)
                audio_bytes.extend(struct.pack('<h', sample_int))
            
            wav_file.writeframes(bytes(audio_bytes))
        
        # Jouer le fichier
        os.system(f"aplay {temp_file} &")
        
        # Nettoyer le fichier temporaire après un délai
        def cleanup():
            time.sleep(3)
            try:
                os.remove(temp_file)
            except:
                pass
        
        threading.Thread(target=cleanup, daemon=True).start()
        
    def setup_ui(self):
        """Configuration de l'interface utilisateur"""
        # Frame principal
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Panneau de contrôle (gauche)
        control_frame = ttk.LabelFrame(main_frame, text="🎮 Contrôles", padding=10)
        control_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        
        # Configuration des dés
        dice_config_frame = ttk.LabelFrame(control_frame, text="Configuration des Dés", padding=10)
        dice_config_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Type de dé
        ttk.Label(dice_config_frame, text="Type de dé:").grid(row=0, column=0, sticky=tk.W, pady=2)
        self.dice_type_var = tk.StringVar(value="D6 (1-6)")
        dice_type_combo = ttk.Combobox(dice_config_frame, textvariable=self.dice_type_var, 
                                     values=["D6 (1-6)", "D10 (1-10)", "D20 (1-20)", "D100 (1-100)"],
                                     state="readonly", width=15)
        dice_type_combo.grid(row=0, column=1, sticky=tk.W, pady=2)
        
        # Nombre de dés
        ttk.Label(dice_config_frame, text="Nombre de dés:").grid(row=1, column=0, sticky=tk.W, pady=2)
        self.num_dice_var = tk.IntVar(value=1)
        num_dice_spin = ttk.Spinbox(dice_config_frame, from_=1, to=10, textvariable=self.num_dice_var, width=15)
        num_dice_spin.grid(row=1, column=1, sticky=tk.W, pady=2)
        
        # Nombre de lancers
        ttk.Label(dice_config_frame, text="Nombre de lancers:").grid(row=2, column=0, sticky=tk.W, pady=2)
        self.num_rolls_var = tk.IntVar(value=100)
        num_rolls_spin = ttk.Spinbox(dice_config_frame, from_=1, to=10000, textvariable=self.num_rolls_var, width=15)
        num_rolls_spin.grid(row=2, column=1, sticky=tk.W, pady=2)
        
        # Boutons de contrôle
        button_frame = ttk.Frame(control_frame)
        button_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.roll_button = ttk.Button(button_frame, text="🎲 Lancer les Dés", command=self.roll_dice)
        self.roll_button.pack(fill=tk.X, pady=2)
        
        self.auto_roll_button = ttk.Button(button_frame, text="⚡ Simulation Automatique", command=self.toggle_auto_simulation)
        self.auto_roll_button.pack(fill=tk.X, pady=2)
        
        self.clear_button = ttk.Button(button_frame, text="🗑️ Effacer", command=self.clear_results)
        self.clear_button.pack(fill=tk.X, pady=2)
        
        # Vitesse de simulation
        speed_frame = ttk.LabelFrame(control_frame, text="Vitesse de simulation", padding=10)
        speed_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.speed_var = tk.IntVar(value=5)
        speed_scale = ttk.Scale(speed_frame, from_=1, to=10, variable=self.speed_var, orient=tk.HORIZONTAL)
        speed_scale.pack(fill=tk.X)
        
        # Contrôles audio
        audio_frame = ttk.LabelFrame(control_frame, text="🔊 Audio", padding=10)
        audio_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.sound_enabled_var = tk.BooleanVar(value=True)
        sound_check = ttk.Checkbutton(audio_frame, text="Activer les sons", variable=self.sound_enabled_var)
        sound_check.pack(anchor=tk.W)
        
        volume_frame = ttk.Frame(audio_frame)
        volume_frame.pack(fill=tk.X, pady=(5, 0))
        
        ttk.Label(volume_frame, text="Volume:").pack(side=tk.LEFT)
        self.volume_var = tk.DoubleVar(value=0.5)
        volume_scale = ttk.Scale(volume_frame, from_=0.0, to=1.0, variable=self.volume_var, orient=tk.HORIZONTAL)
        volume_scale.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(5, 0))
        
        # Zone d'animation des dés
        animation_frame = ttk.LabelFrame(control_frame, text="🎲 Animation des Dés", padding=10)
        animation_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.dice_display = tk.Text(animation_frame, height=8, width=25, 
                                  font=("Courier", 10), bg="#2c3e50", fg="#ecf0f1",
                                  state="disabled", relief="sunken", bd=2)
        self.dice_display.pack(fill=tk.BOTH, expand=True)
        
        # Résultats textuels
        results_frame = ttk.LabelFrame(control_frame, text="📊 Résultats", padding=10)
        results_frame.pack(fill=tk.BOTH, expand=True)
        
        self.results_text = scrolledtext.ScrolledText(results_frame, height=6, width=30)
        self.results_text.pack(fill=tk.BOTH, expand=True)
        
        # Zone de visualisation (droite)
        viz_frame = ttk.LabelFrame(main_frame, text="📈 Visualisations", padding=10)
        viz_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Graphique matplotlib
        self.figure = Figure(figsize=(8, 6), dpi=100)
        self.canvas = FigureCanvasTkAgg(self.figure, viz_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Statistiques
        stats_frame = ttk.LabelFrame(viz_frame, text="📋 Statistiques", padding=10)
        stats_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.stats_labels = {}
        stats = ["Total", "Moyenne", "Médiane", "Écart-type", "Min", "Max"]
        
        for i, stat in enumerate(stats):
            row = i // 2
            col = (i % 2) * 2
            ttk.Label(stats_frame, text=f"{stat}:").grid(row=row, column=col, sticky=tk.W, padx=(0, 5))
            label = ttk.Label(stats_frame, text="N/A", font=("Arial", 10, "bold"))
            self.stats_labels[stat] = label
            label.grid(row=row, column=col+1, sticky=tk.W)
        
    def get_dice_max(self):
        """Récupère la valeur maximale du dé sélectionné"""
        dice_types = {"D6 (1-6)": 6, "D10 (1-10)": 10, 
                     "D20 (1-20)": 20, "D100 (1-100)": 100}
        return dice_types[self.dice_type_var.get()]
        
    def roll_dice(self):
        """Lance les dés une fois avec animation"""
        if self.animation_running:
            return
            
        dice_max = self.get_dice_max()
        num_dice = self.num_dice_var.get()
        
        # Génération des résultats finaux
        roll_results = [random.randint(1, dice_max) for _ in range(num_dice)]
        total = sum(roll_results)
        
        # Démarrer l'animation
        self.animate_dice_roll(roll_results, total)
        
    def animate_dice_roll(self, final_results, total):
        """Anime le lancer des dés"""
        self.animation_running = True
        self.roll_button.config(state="disabled")
        
        # Jouer le son de lancer
        self.play_sound('roll')
        
        # Durée de l'animation (en frames)
        animation_frames = 20
        frame_delay = 100  # ms entre chaque frame
        
        def animation_thread():
            dice_max = self.get_dice_max()
            num_dice = self.num_dice_var.get()
            
            for frame in range(animation_frames):
                if not self.animation_running:
                    break
                    
                # Générer des valeurs aléatoires pour l'animation
                if frame < animation_frames - 3:
                    # Phase de rotation rapide
                    current_results = [random.randint(1, dice_max) for _ in range(num_dice)]
                else:
                    # Phase de ralentissement vers le résultat final
                    current_results = final_results
                
                # Mettre à jour l'affichage
                self.root.after(0, lambda r=current_results: self.update_dice_display(r))
                
                # Attendre avant la prochaine frame
                time.sleep(frame_delay / 1000.0)
            
            # Animation terminée
            self.root.after(0, lambda: self.finish_dice_roll(final_results, total))
        
        # Lancer l'animation dans un thread séparé
        thread = threading.Thread(target=animation_thread)
        thread.daemon = True
        thread.start()
        
    def update_dice_display(self, results):
        """Met à jour l'affichage des dés"""
        self.dice_display.config(state="normal")
        self.dice_display.delete(1.0, tk.END)
        
        # Afficher chaque dé
        for i, result in enumerate(results):
            if result <= 6:  # Seulement pour les dés D6
                dice_face = self.dice_faces[result]
                self.dice_display.insert(tk.END, f"Dé {i+1}:\n{dice_face}\n\n")
            else:
                # Pour les autres types de dés, afficher juste le nombre
                self.dice_display.insert(tk.END, f"Dé {i+1}: [{result}]\n\n")
        
        self.dice_display.config(state="disabled")
        
    def finish_dice_roll(self, roll_results, total):
        """Termine le lancer de dés"""
        self.animation_running = False
        self.roll_button.config(state="normal")
        
        # Ajout aux résultats
        self.results.extend(roll_results)
        
        # Vérifier les résultats spéciaux
        self.check_special_results(roll_results)
        
        # Affichage du résultat
        result_text = f"Lancer: {roll_results} = {total}\n"
        self.results_text.insert(tk.END, result_text)
        self.results_text.see(tk.END)
        
        # Jouer le son de résultat
        self.play_sound('result')
        
        # Mise à jour des visualisations
        self.update_visualizations()
        
    def check_special_results(self, roll_results):
        """Vérifie les résultats spéciaux et joue les sons appropriés"""
        dice_max = self.get_dice_max()
        
        # Vérifier les doubles/triples/etc.
        if len(roll_results) > 1:
            if len(set(roll_results)) == 1:  # Tous les dés ont la même valeur
                self.play_sound('victory')
                return
        
        # Vérifier les résultats maximaux
        if all(result == dice_max for result in roll_results):
            self.play_sound('victory')
            return
            
        # Vérifier les résultats minimaux
        if all(result == 1 for result in roll_results):
            self.play_sound('victory')
            return
        
    def toggle_auto_simulation(self):
        """Active/désactive la simulation automatique"""
        if not self.simulation_running:
            self.start_auto_simulation()
        else:
            self.stop_auto_simulation()
            
    def start_auto_simulation(self):
        """Démarre la simulation automatique"""
        if self.animation_running:
            return
            
        self.simulation_running = True
        self.auto_roll_button.config(text="⏹️ Arrêter")
        self.roll_button.config(state="disabled")
        
        # Vitesse basée sur le slider
        speed = self.speed_var.get()
        interval = max(200, 1000 - (speed * 80))  # 200ms à 1000ms (plus lent pour l'animation)
        
        self.auto_timer = self.root.after(interval, self.auto_roll)
        
    def stop_auto_simulation(self):
        """Arrête la simulation automatique"""
        self.simulation_running = False
        self.auto_roll_button.config(text="⚡ Simulation Automatique")
        self.roll_button.config(state="normal")
        
        if self.auto_timer:
            self.root.after_cancel(self.auto_timer)
            self.auto_timer = None
            
    def auto_roll(self):
        """Lance automatiquement les dés"""
        if len(self.results) >= self.num_rolls_var.get():
            self.stop_auto_simulation()
            return
            
        self.roll_dice()
        
        # Programmer le prochain lancer
        if self.simulation_running:
            speed = self.speed_var.get()
            interval = max(200, 1000 - (speed * 80))  # Plus lent pour l'animation
            self.auto_timer = self.root.after(interval, self.auto_roll)
        
    def clear_results(self):
        """Efface tous les résultats"""
        self.results = []
        self.results_text.delete(1.0, tk.END)
        
        # Effacer aussi l'affichage des dés
        self.dice_display.config(state="normal")
        self.dice_display.delete(1.0, tk.END)
        self.dice_display.config(state="disabled")
        
        self.update_visualizations()
        
    def update_visualizations(self):
        """Met à jour les graphiques et statistiques"""
        if not self.results:
            self.figure.clear()
            self.canvas.draw()
            for label in self.stats_labels.values():
                label.config(text="N/A")
            return
            
        # Calcul des statistiques
        results_array = np.array(self.results)
        stats = {
            "Total": len(self.results),
            "Moyenne": f"{np.mean(results_array):.2f}",
            "Médiane": f"{np.median(results_array):.2f}",
            "Écart-type": f"{np.std(results_array):.2f}",
            "Min": str(np.min(results_array)),
            "Max": str(np.max(results_array))
        }
        
        # Mise à jour des labels
        for stat, value in stats.items():
            self.stats_labels[stat].config(text=str(value))
            
        # Création du graphique
        self.figure.clear()
        
        # Histogramme
        ax1 = self.figure.add_subplot(211)
        dice_max = self.get_dice_max()
        bins = range(1, dice_max + 2)
        ax1.hist(self.results, bins=bins, alpha=0.7, color='skyblue', edgecolor='black')
        ax1.set_title('Distribution des Résultats')
        ax1.set_xlabel('Valeur du Dé')
        ax1.set_ylabel('Fréquence')
        ax1.grid(True, alpha=0.3)
        
        # Graphique de tendance
        ax2 = self.figure.add_subplot(212)
        if len(self.results) > 1:
            cumulative_avg = np.cumsum(self.results) / np.arange(1, len(self.results) + 1)
            ax2.plot(cumulative_avg, color='red', linewidth=2)
            ax2.set_title('Moyenne Cumulative')
            ax2.set_xlabel('Nombre de Lancers')
            ax2.set_ylabel('Moyenne')
            ax2.grid(True, alpha=0.3)
            
            # Ligne théorique
            theoretical_mean = (dice_max + 1) / 2
            ax2.axhline(y=theoretical_mean, color='green', linestyle='--', 
                       label=f'Théorique: {theoretical_mean}')
            ax2.legend()
        
        self.figure.tight_layout()
        self.canvas.draw()

    def run(self):
        """Lance l'application"""
        self.root.mainloop()

def main():
    try:
        app = DiceSimulator()
        app.run()
    except ImportError as e:
        print(f"Erreur d'importation: {e}")
        print("Assurez-vous d'avoir installé matplotlib et numpy:")
        print("pip install matplotlib numpy")
    except Exception as e:
        print(f"Erreur: {e}")

if __name__ == "__main__":
    main()