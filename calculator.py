import customtkinter as ctk

# Tema ayarları
ctk.set_appearance_mode("dark")  # dark veya light olabilir
ctk.set_default_color_theme("blue")

# Tuş dizilimi
buttons = [
    ["AC", "+/-", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

# Renkler
COLOR_LIGHT_GRAY = "#D4D4D2"
COLOR_BLACK = "#1C1C1C"
COLOR_DARK_GRAY = "#505050"
COLOR_ORANGE = "#FF9500"
COLOR_WHITE = "#FFFFFF"

# Sağ ve üst kısım tuşları
right_symbols = ["/", "*", "-", "+", "="]
top_symbols = ["AC", "+/-", "%", "√"]

# Pencere
window = ctk.CTk()
window.title("Calculator")
window.resizable(False, False)
window.configure(fg_color="#FFFFFF")

# Ekran etiketi
label = ctk.CTkLabel(window, text="0", font=("Arial", 45),
                     fg_color="#222831", text_color="#FFFFFF",
                     anchor="e", padx=20)
label.grid(row=0, column=0, columnspan=4, sticky="we")

# Hesaplama için değer
current = ""

# Buton tıklama fonksiyonu
def button_clicked(value):
    global current
    if value == "AC":
        current = ""
    elif value == "=":
        try:
            current = str(eval(current))
        except Exception:
            current = "Error"
    elif value == "√":
        try:
            current = str(eval(f"({current})**0.5"))
        except Exception:
            current = "Error"
    else:
        current += value

    label.configure(text=current if current else "0")

# Butonları oluştur
for r, row in enumerate(buttons):
    for c, val in enumerate(row):
        if val in top_symbols:
            bg = COLOR_LIGHT_GRAY
            fg = COLOR_BLACK
        elif val in right_symbols:
            bg = COLOR_ORANGE
            fg = COLOR_BLACK
        else:
            bg = COLOR_DARK_GRAY
            fg = COLOR_WHITE

        btn = ctk.CTkButton(window,
                            text=val,
                            font=("Arial", 25),
                            fg_color=bg,
                            text_color=fg,
                            hover_color=bg,
                            corner_radius=25,   # 🟢 kenarları yuvarlatır
                            command=lambda v=val: button_clicked(v))
        btn.grid(row=r+1, column=c, sticky="nsew", padx=5, pady=5)

# Grid ayarları
for i in range(5):
    window.grid_rowconfigure(i+1, weight=1)
for j in range(4):
    window.grid_columnconfigure(j, weight=1)

# Pencere boyutu ve ortalama
window.geometry("400x600")
window.update()
w = window.winfo_width()
h = window.winfo_height()
sw = window.winfo_screenwidth()
sh = window.winfo_screenheight()
x = int((sw - w) / 2)
y = int((sh - h) / 2)
window.geometry(f"{w}x{h}+{x}+{y}")

window.mainloop()
