import tkinter
from email.mime import text
from tkinter import *
from tkinter import messagebox
import base64


def encode(key, clear):
    enc = []
    # Hem anahtarı hem de metni bayt formatına çeviriyoruz
    key = key.encode('utf-8')
    clear = clear.encode('utf-8')

    for i in range(len(clear)):
        key_c = key[i % len(key)]
        # Bayt değerlerini toplayıp 256 modunda tutuyoruz
        enc_c = (clear[i] + key_c) % 256
        enc.append(enc_c)

    # Listeyi direkt bytes objesine çevirip base64 yapıyoruz
    return base64.urlsafe_b64encode(bytes(enc)).decode('utf-8')


def decode(key, enc):
    # Base64 string'i bayt dizisine geri çeviriyoruz
    enc_data = base64.urlsafe_b64decode(enc.encode('utf-8'))
    key = key.encode('utf-8')
    dec = []

    for i in range(len(enc_data)):
        key_c = key[i % len(key)]
        # Çıkarma işlemi yapıp negatif değerleri engellemek için +256
        dec_c = (enc_data[i] - key_c + 256) % 256
        dec.append(dec_c)

    return bytes(dec).decode('utf-8')







# --- Test ---
#anahtar = "benim_gizli_anahtarim"
#mesaj = "Selam Gemini!"

#sifreli = encode(anahtar, mesaj)
#print(f"Şifreli: {sifreli}")

#cozulmüs = decode(anahtar, sifreli)
#print(f"Çözülmüş: {cozulmüs}")



def save_encrypt():
    title = secret_info_entry.get()
    message = secret_info_entry2.get("1.0", END)
    master_secret = master_secret_entry.get()

    if len(title) == 0 or len(message) == 0 or len(master_secret) == 0:
        messagebox.showinfo("Error", "Please enter all info")

    else:
        #encrypted
        message_encrypted = encode(master_secret, message)
        try:
            with open("mysecret.txt" , "a") as data_file:
                 data_file.write(f"\n{title}\n{message_encrypted}")
        except FileNotFoundError:

            with open("mysecret.txt" , "w") as data_file:
                 data_file.write(f"\n{title}\n{message_encrypted}")


def decrypt_encrypt():
    message_encrypt = secret_info_entry2.get("1.0", END).strip()
    master_secret = master_secret_entry.get()

    if len(message_encrypt) == 0 or len(master_secret) == 0:
        messagebox.showinfo("Error", "Please enter all info")

    else:
        try:
            decrypt_message = decode(master_secret, message_encrypt)
            secret_info_entry2.delete("1.0" , END)
            secret_info_entry2.insert("1.0" , decrypt_message)
        except:
            messagebox.showinfo("Error", "Please enter all info")




FONT =("verdana",15,"normal")
window = tkinter.Tk()
window.title("Gizli Not")
window.config(padx=30, pady=30)

#photo

photo = PhotoImage(file="6463383.png")
canvas = Canvas(width=200, height=200)
canvas.create_image(100,100, image=photo)
canvas.pack()

#label
secret_info_label= tkinter.Label(text="Enter Your Title",font=FONT)
secret_info_label.pack()

#entry
secret_info_entry = Entry(width=35)
secret_info_entry.pack()

#2label

secret_info_label2 =tkinter.Label(text="Enter Your Secret", font=FONT)
secret_info_label2.pack()

secret_info_entry2 = Text(width=30, height=20)
secret_info_entry2.pack()

#master
master_secret_label = tkinter.Label(text="Master Secret Key",font=FONT)
master_secret_label.pack()

master_secret_entry = Entry(width=35)
master_secret_entry.pack()

#savebutton
save_button =Button(text="Save & Encrypt",command=save_encrypt)
save_button.pack()
#Decryptbutton
decrypt_button = Button(text="Decrypt", command=decrypt_encrypt)
decrypt_button.pack()


window.mainloop()
