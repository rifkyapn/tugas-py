# Pengenalan fungsi-fungsi dari program
# while True = Berfungsi sebagai pengulangan secara terus menerus (infinity loop)
# try & except = Berfungsi sebagai percobaan kode dan jika kode error maka akan ditangkap oleh except
# break = Berupa fungsi untuk keluar dari program/menghentikan program


# Studi Kasus 1: Program menentukan angka ganjil/genap

while True:
  try:
    # Input bilangan berupa integer
    bilangan = int(input("Masukkan bilangan (int):"))
  
   # Percabangan menggunakan if dan else (untuk menentukan bilangan ganjil/genap)
   # Jika bilangan modulus 2 = 0, maka tampilkan output "Bilangan genap"
    if bilangan % 2 == 0:
      print(f"Bilangan {bilangan} adalah genap")
  
    # Jika kondisi tidak cocok dengan kondisi sebelumnya, maka tampilkan output "Bilangan ganjil"
    else:
      print(f"Bilangan {bilangan} adalah ganjil")
    
    break
  except ValueError:
    print("Tidak bisa input selain integer!")


# Studi Kasus 2: Program cek nilai ujian

while True:
  try:
    # Input nilai berupa integer
    nilai = int(input("Masukkan nilai(int): "))
    
    # Percabangan menggunakan if dan else (untuk menentukan lulus/tidak lulhs)
    # Jika nilai >= 75, maka tampilkan output "Srlamat, anda lulus!"
    if nilai >= 75:
      print("Selamat, anda lulus!")
      
    # Jika kondisi tidak cocok dengan kondisi sebelumnya, maka tampilkan output "Mohon maaf, anda tidak lulus."
    else:
      print("Mohon maaf, anda tidak lulus.")
  
    break
  except ValueError:
    print("Tidak bisa input selain integer!")


# Studi Kasus 3: Program kategori umur

while True:
  try:
    # Input umur berupa integer
    umur = int(input("Masukkan umur(int): "))
      
    # Cek kondisi berupa if(jika), elif(selain jika), dan else(selain semua kondisi)
    if umur < 12:
      print("Anda adalah anak-anak")
    elif umur >= 12 & umur <= 17:
      print("Anda adalah remaja")
    elif umur > 17 & umur < 60:
      print("Anda adalah dewasa")
    else:
      print("Anda adalah lansia")
  
    break
  except ValueError:
    print("Tidak bisa input selain integer!")
