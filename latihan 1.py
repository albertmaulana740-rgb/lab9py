txt = 'Hello World'

# Hitung jumlah karakternya
jumlah_karakter = len(txt)
print("Jumlah karakter:", jumlah_karakter)

# Ambil karakter terakhir
karakter_terakhir = txt[-1]
print("Karakter terakhir:", karakter_terakhir)

# Ambil karakter index ke-2 sampai index ke-4 (llo)
substring = txt[2:5]
print("Index 2 sampai 4:", substring)

# Hilangkan spasi pada text (HelloWorld)
tanpa_spasi = txt.replace(" ", "")
print("Tanpa spasi:", tanpa_spasi)

# Ubah text menjadi huruf besar
huruf_besar = txt.upper()
print("Huruf besar:", huruf_besar)

# Ubah text menjadi huruf kecil
huruf_kecil = txt.lower()
print("Huruf kecil:", huruf_kecil)

# Ganti karakter H dengan karakter J
ganti_karakter = txt.replace("H", "J")
print("Ganti H dengan J:", ganti_karakter)