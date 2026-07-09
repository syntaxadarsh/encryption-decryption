

import tkinter as tk
from tkinter import messagebox
from cryptography.fernet import Fernet, InvalidToken



KEY = Fernet.generate_key()
cipher = Fernet(KEY)



root = tk.Tk()
root.title("Text Encryption & Decryption Tool")
root.geometry("560x480")
root.configure(bg="#f0f2f5")

FONT_TITLE = ("Segoe UI", 16, "bold")
FONT_LABEL = ("Segoe UI", 11, "bold")
FONT_TEXT = ("Segoe UI", 10)


container = tk.Frame(root, bg="#f0f2f5")
container.pack(fill="both", expand=True)


def clear_container():
    for widget in container.winfo_children():
        widget.destroy()




def show_home_page():
    clear_container()

    tk.Label(container, text="Text Encryption & Decryption Tool",
             font=FONT_TITLE, bg="#f0f2f5", fg="#1a1a2e").pack(pady=40)

    tk.Button(container, text="Go to Encryption Page", bg="#4CAF50", fg="white",
              font=FONT_LABEL, width=25, height=2,
              command=show_encrypt_page).pack(pady=15)

    tk.Button(container, text="Go to Decryption Page", bg="#FF9800", fg="white",
              font=FONT_LABEL, width=25, height=2,
              command=show_decrypt_page).pack(pady=15)



def show_encrypt_page():
    clear_container()

    tk.Label(container, text="Encrypt Text", font=FONT_TITLE,
             bg="#f0f2f5", fg="#1a1a2e").pack(pady=15)

    tk.Label(container, text="Enter text:", font=FONT_TEXT, bg="#f0f2f5").pack(anchor="w", padx=20)
    entry_plain = tk.Text(container, height=6, width=55, font=FONT_TEXT)
    entry_plain.pack(padx=20, pady=8)

    def encrypt_and_copy():
        plain_text = entry_plain.get("1.0", tk.END).strip()

        if not plain_text:
            messagebox.showwarning("Input Needed", "Please enter some text to encrypt.")
            return

        encrypted_str = cipher.encrypt(plain_text.encode()).decode()

        
        root.clipboard_clear()
        root.clipboard_append(encrypted_str)
        root.update()  # keeps clipboard content available after the app loses focus

        messagebox.showinfo("Success", "Encryption Successful!\nEncrypted text copied to clipboard.")

        
        entry_plain.delete("1.0", tk.END)

    tk.Button(container, text="Encrypt", bg="#4CAF50", fg="white",
              font=FONT_LABEL, width=15, command=encrypt_and_copy).pack(pady=15)

    tk.Button(container, text="⬅ Back to Home", bg="#607D8B", fg="white",
              font=FONT_TEXT, command=show_home_page).pack(pady=10)



def show_decrypt_page():
    clear_container()

    tk.Label(container, text="Decrypt Text", font=FONT_TITLE,
             bg="#f0f2f5", fg="#1a1a2e").pack(pady=15)

    tk.Label(container, text="Enter encrypted code:", font=FONT_TEXT, bg="#f0f2f5").pack(anchor="w", padx=20)
    entry_encrypted = tk.Text(container, height=4, width=55, font=FONT_TEXT)
    entry_encrypted.pack(padx=20, pady=8)

    tk.Label(container, text="Original text:", font=FONT_TEXT, bg="#f0f2f5").pack(anchor="w", padx=20)
    result_decrypted = tk.Text(container, height=6, width=55, font=FONT_TEXT, state="disabled")
    result_decrypted.pack(padx=20, pady=8)

    def decrypt_text():
        encrypted_str = entry_encrypted.get("1.0", tk.END).strip()

        if not encrypted_str:
            messagebox.showwarning("Input Needed", "Please enter the encrypted code to decrypt.")
            return

        try:
            decrypted_str = cipher.decrypt(encrypted_str.encode()).decode()

            result_decrypted.config(state="normal")
            result_decrypted.delete("1.0", tk.END)
            result_decrypted.insert(tk.END, decrypted_str)
            result_decrypted.config(state="disabled")

            messagebox.showinfo("Success", "Decryption Successful!")

        except InvalidToken:
            messagebox.showerror("Error", "Invalid encrypted code, or it was not encrypted in this session.")

    tk.Button(container, text="Decrypt", bg="#FF9800", fg="white",
              font=FONT_LABEL, width=15, command=decrypt_text).pack(pady=10)

    tk.Button(container, text="⬅ Back to Home", bg="#607D8B", fg="white",
              font=FONT_TEXT, command=show_home_page).pack(pady=10)



show_home_page()
root.mainloop()
