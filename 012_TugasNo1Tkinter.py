import tkinter as tk
import pygame

# Inisialisasi mixer pygame
pygame.mixer.init()

# Fungsi untuk memainkan suara
def play_sound(filename):
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()

# Kelas induk Animal
class Animal:
    sound = "bebek.mp3"
    text = "Kwek kwek"

    def make_sound(self):
        play_sound(self.sound)
        return self.text

class Bird(Animal):
    sound = "burung.mp3"
    text = "Cuit cuit"

class Dog(Animal):
    sound = "anjing.mp3"
    text = "Guk guk"

class Elephant(Animal):
    sound = "gajah.mp3"
    text = "Pawooo!"

class Sheep(Animal):
    sound = "domba.mp3"
    text = "Mbeee!"

class Turkey(Animal):
    sound = "ayamturkey.mp3"
    text = "Glu glu"

def show_sound(animal):
    label_result.config(text=animal.make_sound())

root = tk.Tk()
root.geometry("500x480")
root.title("Polimorfisme di Tkinter")

label_result = tk.Label(root,
                        text="Klik salah satu tombol untuk mendengar suara hewan.",
                        font=("Arial", 14))
label_result.pack(pady=20)

animals = [
    ("Burung", Bird),
    ("Anjing", Dog),
    ("Gajah", Elephant),
    ("Domba", Sheep),
    ("Ayam Turkey", Turkey),
    ("Hewan Umum", Animal)
]

for label, cls in animals:
    tk.Button(root, text=label, font=("Arial", 12),
              command=lambda c=cls: show_sound(c())).pack(pady=5)

root.mainloop()
