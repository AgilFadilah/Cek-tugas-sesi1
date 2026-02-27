harga = float(input("Masukan Harga Barang: "))
if harga >= 100000:
    diskon = harga * 0.10
    total_bayar = harga - diskon
    print("Anda mendapatkan diskon 10%")
    print("Jumlah diskon: ", diskon)
else:
    total_bayar = harga
    print("Tidak Mendapat Diskon!!") 
print("Total yang harus dibayar", total_bayar)