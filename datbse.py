import hashlib

# Database sederhana menggunakan dictionary {username: hash_password}
user_db = {}

def hash_password(password):
    """Mengubah password menjadi hash SHA-256."""
    return hashlib.sha256(password.encode()).hexdigest()

def registrasi():
    print("\n--- MENU REGISTRASI ---")
    username = input("Masukkan username baru: ")
    
    if username in user_db:
        print("Error: Username sudah terdaftar!")
        return

    password = input("Masukkan password: ")
    
    # Proses Hashing
    hashed = hash_password(password)
    
    # Menyimpan username dan hash
    user_db[username] = hashed
    
    print(f"User berhasil didaftarkan!")
    print(f"Hash Password disimpan: {hashed}")

def login():
    print("\n--- MENU LOGIN ---")
    username = input("Username: ")
    password = input("Password: ")

    # Ambil hash yang tersimpan berdasarkan username
    stored_hash = user_db.get(username)

    if stored_hash:
        # Verifikasi: Hash password input dan bandingkan dengan yang disimpan
        input_hash = hash_password(password)
        
        if input_hash == stored_hash:
            print("STATUS: Login Berhasil!")
        else:
            print("STATUS: Login Gagal! Password salah.")
    else:
        print("STATUS: Login Gagal! Username tidak ditemukan.")

# Program Utama
def main():
    while True:
        print("\n=== SISTEM AUTENTIKASI SHA-256 ===")
        print("1. Registrasi")
        print("2. Login")
        print("3. Keluar")
        pilihan = input("Pilih menu (1/2/3): ")

        if pilihan == '1':
            registrasi()
        elif pilihan == '2':
            login()
        elif pilihan == '3':
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()