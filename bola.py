jumlah_bola = int(input("berapa uang anda:  "))
harga_bola = 1500

bola_yang_diperoleh = jumlah_bola // harga_bola
sisa_uang = jumlah_bola % harga_bola

print(f"Anda bisa mendapatkan bola sebanyak: {bola_yang_diperoleh} buah")
print(f"Sisa uang anda adalah: Rp {sisa_uang}")