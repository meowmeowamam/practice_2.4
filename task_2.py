import tkinter as tk
from tkinter import messagebox
import requests
from PIL import Image, ImageTk
from io import BytesIO
from threading import Thread

CAT_API_URL = "https://api.thecatapi.com/v1/images/search"
DOG_API_URL = "https://dog.ceo/api/breeds/image/random"

class CatDogApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Генератор котов и собак")
        self.root.geometry("600x700")
        self.root.resizable(True, True)
        
        self.root.configure(bg="#fdf6e3")
        
        title = tk.Label(
            root,
            text="🐱 Генератор котов и собак 🐶",
            font=("Arial", 20, "bold"),
            bg="#fdf6e3",
            fg="#2c3e50"
        )
        title.pack(pady=20)
        
        # Рамка для изображения
        self.image_frame = tk.Frame(
            root,
            bg="#fff",
            relief="ridge",
            bd=3,
            width=500,
            height=400
        )
        self.image_frame.pack(pady=10, padx=10)
        self.image_frame.pack_propagate(False)
        
        # Метка для изображения
        self.image_label = tk.Label(
            self.image_frame,
            bg="#fff",
            text="🐾\n\nНажмите кнопку\nчтобы получить\nфото питомца",
            font=("Arial", 24),
            fg="#bdc3c7"
        )
        self.image_label.pack(fill="both", expand=True)
        
        self.current_image = None   # Текущее изображение
        
        button_frame = tk.Frame(root, bg="#fdf6e3")
        button_frame.pack(pady=20)
        
        self.cat_btn = tk.Button(
            button_frame,
            text="🐱 Получить кота 🐱",
            font=("Arial", 14, "bold"),
            bg="#e74c3c",
            fg="white",
            command=self.get_cat,
            width=20,
            height=2
        )
        self.cat_btn.pack(side="left", padx=10)
        
        self.dog_btn = tk.Button(
            button_frame,
            text="🐶 Получить собаку 🐶",
            font=("Arial", 14, "bold"),
            bg="#3498db",
            fg="white",
            command=self.get_dog,
            width=20,
            height=2
        )
        self.dog_btn.pack(side="left", padx=10)
        
        # Счётчик
        self.counter_frame = tk.Frame(root, bg="#fdf6e3")
        self.counter_frame.pack(pady=10)
        
        self.cat_count = 0
        self.dog_count = 0
        
        self.cat_count_label = tk.Label(
            self.counter_frame,
            text=f"🐱 Котов получено: {self.cat_count}",
            font=("Arial", 12),
            bg="#fdf6e3",
            fg="#e74c3c"
        )
        self.cat_count_label.pack(side="left", padx=20)
        
        self.dog_count_label = tk.Label(
            self.counter_frame,
            text=f"🐶 Собак получено: {self.dog_count}",
            font=("Arial", 12),
            bg="#fdf6e3",
            fg="#3498db"
        )
        self.dog_count_label.pack(side="left", padx=20)
        
        # Статусбар
        self.status_var = tk.StringVar()
        self.status_var.set("Нажмите на кнопку, чтобы получить фото питомца!")
        status_bar = tk.Label(
            root,
            textvariable=self.status_var,
            relief="sunken",
            anchor="w",
            bg="#fdf6e3",
            fg="#7f8c8d"
        )
        status_bar.pack(side="bottom", fill="x")
        
        self.last_cat_url = None
        self.last_dog_url = None
    
    def get_cat(self):
        self.status_var.set("Ищу кота... 🐱")
        self.disable_buttons()
        
        thread = Thread(target=self.fetch_cat, daemon=True)
        thread.start()
    
    def get_dog(self):
        self.status_var.set("Ищу собаку... 🐶")
        self.disable_buttons()
        
        thread = Thread(target=self.fetch_dog, daemon=True)
        thread.start()
    
    def fetch_cat(self):
        try:
            response = requests.get(CAT_API_URL, timeout=15)
            
            if response.status_code == 200:
                data = response.json()
                if data and len(data) > 0:
                    image_url = data[0].get("url")
                    if image_url:
                        self.root.after(0, self.load_image, image_url, "cat")
                        return
            
            self.root.after(0, lambda: messagebox.showerror("Ошибка", "Не удалось получить фото кота"))
            self.root.after(0, self.enable_buttons)
            self.root.after(0, lambda: self.status_var.set("Ошибка получения фото"))
            
        except requests.exceptions.ConnectionError:
            self.root.after(0, lambda: messagebox.showerror("Ошибка", "Нет подключения к интернету"))
            self.root.after(0, self.enable_buttons)
            self.root.after(0, lambda: self.status_var.set("Ошибка подключения"))
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Ошибка", str(e)))
            self.root.after(0, self.enable_buttons)
            self.root.after(0, lambda: self.status_var.set("Неизвестная ошибка"))
    
    def fetch_dog(self):
        try:
            response = requests.get(DOG_API_URL, timeout=15)
            
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "success":
                    image_url = data.get("message")
                    if image_url:
                        self.root.after(0, self.load_image, image_url, "dog")
                        return
            
            self.root.after(0, lambda: messagebox.showerror("Ошибка", "Не удалось получить фото собаки"))
            self.root.after(0, self.enable_buttons)
            self.root.after(0, lambda: self.status_var.set("Ошибка получения фото"))
            
        except requests.exceptions.ConnectionError:
            self.root.after(0, lambda: messagebox.showerror("Ошибка", "Нет подключения к интернету"))
            self.root.after(0, self.enable_buttons)
            self.root.after(0, lambda: self.status_var.set("Ошибка подключения"))
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Ошибка", str(e)))
            self.root.after(0, self.enable_buttons)
            self.root.after(0, lambda: self.status_var.set("Неизвестная ошибка"))
    
    def load_image(self, url, animal_type):
        def download():
            try:
                self.root.after(0, lambda: self.image_label.config(
                    text="🔄 Загрузка изображения...",
                    font=("Arial", 16)
                ))
                
                response = requests.get(url, timeout=15)
                if response.status_code == 200:
                    img_data = response.content
                    img = Image.open(BytesIO(img_data))
                    
                    img.thumbnail((500, 400), Image.Resampling.LANCZOS)
                    
                    photo = ImageTk.PhotoImage(img)
                    
                    self.root.after(0, self.display_image, photo, animal_type)
                else:
                    self.root.after(0, lambda: messagebox.showerror("Ошибка", "Не удалось загрузить изображение"))
                    self.root.after(0, self.enable_buttons)
                    
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("Ошибка", f"Ошибка загрузки: {e}"))
                self.root.after(0, self.enable_buttons)
        
        Thread(target=download, daemon=True).start()
    
    def display_image(self, photo, animal_type):
        self.image_label.config(image=photo, text="")
        self.image_label.image = photo
        self.current_image = photo
        
        # Обновляем счётчик
        if animal_type == "cat":
            self.cat_count += 1
            self.cat_count_label.config(text=f"🐱 Котов получено: {self.cat_count}")
            self.status_var.set("Кот успешно загружен! 🐱")
        else:
            self.dog_count += 1
            self.dog_count_label.config(text=f"🐶 Собак получено: {self.dog_count}")
            self.status_var.set("Собака успешно загружена! 🐶")
        
        self.enable_buttons()
    
    def disable_buttons(self):
        self.cat_btn.config(state="disabled")
        self.dog_btn.config(state="disabled")
    
    def enable_buttons(self):
        self.cat_btn.config(state="normal")
        self.dog_btn.config(state="normal")

if __name__ == "__main__":
    root = tk.Tk()
    app = CatDogApp(root)
    root.mainloop()