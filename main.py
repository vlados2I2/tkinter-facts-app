import tkinter as tk
import random

# Список интересных фактов
facts = [
    "Бананы радиоактивны и излучают небольшое количество гамма-излучения.",
    "Человек может обойтись без пищи до 2 месяцев, а без воды — всего несколько дней.",
    "Голубые киты ежедневно потребляют около 4 тонн пищи.",
    "Пчёлы могут распознавать лица людей.",
    "Существует 6 000 видов бананов, а не только один."
]

# Переменная с ссылкой на репозиторий GitHub
git_hub = "https://github.com/vlados2I2/tkinter-facts-app"

def show_fact():
    """Функция для отображения случайного факта"""
    fact = random.choice(facts)
    label.config(text=fact)

# Создание главного окна
root = tk.Tk()
root.title("Интересные факты")
root.geometry("500x250")
root.resizable(False, False)

# Метка для отображения факта
label = tk.Label(
    root,
    text="Нажмите кнопку, чтобы увидеть интересный факт!",
    wraplength=450,
    font=("Arial", 12),
    padx=20,
    pady=20
)
label.pack()

# Кнопка для показа факта
button = tk.Button(
    root,
    text="Показать факт",
    command=show_fact,
    font=("Arial", 11),
    bg="#4CAF50",
    fg="white",
    padx=20,
    pady=10,
    cursor="hand2"
)
button.pack(pady=10)

# Запуск главного цикла
root.mainloop()
