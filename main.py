import sys
import time
import platform

# ===================== SOZLAMALAR =====================
CORRECT_PASSWORD = "3200"
attempts = 0

# ===================== ANDROID (Termux) VERSIYA =====================
def android_brute_force():
    try:
        from colorama import Fore, init
        init(autoreset=True)
        color_available = True
    except:
        color_available = False

    print("\n" + "="*50)
    print("     📱 ANDROID BRUTE FORCE")
    print("="*50)

    start = time.time()
    global attempts

    for guess in itertools.product(range(10), repeat=4):
        pw = ''.join(map(str, guess))
        attempts += 1
        
        if pw == CORRECT_PASSWORD:
            print(f"\n✅ PAROL TOPILDI!")
            print(f"Parol     : {pw}")
            print(f"Urinish   : {attempts}")
            print(f"Vaqt      : {time.time()-start:.2f} soniya")
            break
        
        if attempts % 1000 == 0:
            print(f"Urinish: {attempts} | Sinov: {pw}")

# ===================== PC (Tkinter) VERSIYA =====================
def pc_lock_screen():
    import tkinter as tk
    from tkinter import messagebox

    def check_password(event=None):
        global attempts
        entered = entry.get()
        attempts += 1
        
        if entered == CORRECT_PASSWORD:
            messagebox.showinfo("✅ Muvaffaqiyat", "Parol to‘g‘ri!")
            root.destroy()
        else:
            status_label.config(text=f"❌ Noto‘g‘ri! Urinish: {attempts}", fg="red")
            entry.delete(0, tk.END)
            if attempts >= 5:
                status_label.config(text="⚠️ Ko‘p urinish! 3 soniya kut...", fg="orange")
                root.update()
                time.sleep(3)
                attempts = 0

    root = tk.Tk()
    root.title("System Locked")
    root.attributes("-fullscreen", True)
    root.attributes("-topmost", True)
    root.overrideredirect(True)
    root.configure(bg="#0a0a0a")

    tk.Label(root, text="🛡️ SYSTEM LOCKED", font=("Consolas", 45, "bold"), fg="#ff0000", bg="#0a0a0a").pack(pady=80)
    tk.Label(root, text="Phiber Optik HACKER", font=("Consolas", 20), fg="#00ff00", bg="#0a0a0a").pack(pady=20)

    global entry, status_label
    entry = tk.Entry(root, font=("Consolas", 30), width=12, show="*", justify="center", bg="#1a1a1a", fg="white")
    entry.pack(pady=40)
    entry.focus()

    status_label = tk.Label(root, text="", font=("Consolas", 18), bg="#0a0a0a")
    status_label.pack(pady=20)

    tk.Button(root, text="UNLOCK", font=("Consolas", 18, "bold"), bg="#ff0000", fg="white", height=2, width=20, command=check_password).pack(pady=30)

    entry.bind("<Return>", check_password)
    root.bind("<Escape>", lambda e: root.destroy() if messagebox.askyesno("Chiqish", "Chiqmoqchimisiz?") else None)

    root.mainloop()

# ===================== ASOSIY QISM =====================
if __name__ == "__main__":
    print("Platform aniqlanmoqda...")
    
    system = platform.system()
    
    if system == "Windows" or system == "Linux" or system == "Darwin":  # PC (Windows, Linux, Mac)
        try:
            import itertools  # Tkinter oldin import qilish kerak emas
            print("🖥️  PC rejimi ishga tushmoqda...")
            pc_lock_screen()
        except:
            print("Tkinter o‘rnatilmagan. Oddiy rejim ishlatilmoqda.")
            import itertools
            android_brute_force()
    else:  # Android yoki boshqa
        print("📱 Android / Termux rejimi ishga tushmoqda...")
        import itertools
        android_brute_force()