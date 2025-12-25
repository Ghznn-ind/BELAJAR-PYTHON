print("========== KASIR SEDERHANA ==========")
print("=========== ALFADUROMART ============")
print("=====================================")

print("============ NAMA BARANG ============")

# Masukkan Nama Barang
barang1 = input("Masukkan Nama Barang = ")
barang2 = input("Masukkan Nama Barang = ")
barang3 = input("Masukkan Nama Barang = ")

print("========== ISI STOK BARANG ==========")

# Cek stok dari barang
stok1 = int(input("Berapa Stok " + barang1 + " = ")) #concatenation
stok2 = int(input("Berapa Stok " + barang2 + " = "))
stok3 = int(input("Berapa Stok " + barang3 + " = "))
#stok1 = input(f"Berapa Stok " {barang1} "=") #f-string

print("======= ISI HARGA BELI BARANG =======")

# Harga Beli/Ngestok
harbel1 = float(input("Masukkan Harga Beli " + barang1 + " = "))
harbel2 = float(input("Masukkan Harga Beli " + barang2 + " = "))
harbel3 = float(input("Masukkan Harga Beli " + barang3 + " = "))

print("======= ISI HARGA JUAL BARANG =======")

# Harga barang
harga1 = float(input("Berapa Harga Jual " + barang1 + " = "))
harga2 = float(input("Berapa Harga Jual " + barang2 + " = "))
harga3 = float(input("Berapa Harga Jual " + barang3 + " = "))

print("=========== DISPLAY BARANG ==========")

# Tampilkan Nama,Stok,Harga
print(barang1, "Stok = ", stok1, "Harga = ", harga1)
print(barang2, "Stok = ", stok2, "Harga = ", harga2)
print(barang3, "Stok = ", stok3, "Harga = ", harga3)

# Total Uang Modal Stok Barang
modal1 = harbel1*stok1
modal2 = harbel2*stok2
modal3 = harbel3*stok3

totalModal= modal1+modal2+modal3

print("========= MODAL STOK BARANG =========")

# Tampilkan Total Modal Stok Barang
print("Modal Stok ", barang1, " = ", modal1)
print("Modal Stok ", barang2, " = ", modal2)
print("Modal Stok ", barang3, " = ", modal3)
print("Total Modal ", " = ", totalModal)

print("======== PENJUALAN BARANG =========")

# Barang Terjual
jual1 = int(input(barang1 + " Terjual = "))
jual2 = int(input(barang2 + " Terjual = "))
jual3 = int(input(barang3 + " Terjual = "))

# Sisa Stok,
sisa1 = stok1-jual1
sisa2 = stok2-jual2
sisa3 = stok3-jual3

totalJual = jual1+jual2+jual3

print("=========== SISA BARANG ===========")

# Tampilkan Sisa Stok, Barang Terjual
print(barang1, "Stok Awal = ", stok1, "Tersisa = ", sisa1, "Terjual = ", jual1)
print(barang2, "Stok Awal = ", stok2, "Tersisa = ", sisa2, "Terjual = ", jual2)
print(barang3, "Stok Awal = ", stok3, "Tersisa = ", sisa3, "Terjual = ", jual3)

print("Total Barang Terjual = ", totalJual)

# Uang Untung
untung1 = sisa1*harga1
untung2 = sisa2*harga2
untung3 = sisa3*harga3

totalUntungK = untung1+untung2+untung3

print("========== UNTUNG KOTOR ==========")

# Tampilkan Keuntungan Kotor
print("Keuntungan ", barang1, " = ", untung1)
print("Keuntungan ", barang2, " = ", untung2)
print("Keuntungan ", barang3, " = ", untung3)

print("Total Untung Kotor = ", totalUntungK)

print("========== PENGELURAN ==========")

# Pengeluaran
minus1 = input("Masukkan Pengeluaran = ")
minus11 = float(input("Rp = "))
minus2 = input("Masukkan Pengeluaran = ")
minus22 = float(input("Rp = "))
minus3 = input("Masukkan Pengeluaran = ")
minus33 = float(input("Rp = "))

totalminus = minus11+minus22+minus33

# Untung Bersih
uber1 = harga1-harbel1
uber2 = harga2-harbel2
uber3 = harga3-harbel3

totalUber = uber1+uber2+uber3
totalUntungB = totalUntungK-totalminus-totalUber

print("========== UNTUNG BERSIH ==========")

#  Tampilkan Untung Bersih
print("Dengan Catatan :")
print(barang1, "Dengan Harga Beli = ", harbel1, "Harga Jual = ", harga1, "Maka Untung = ", uber1)
print(barang2, "Dengan Harga Beli = ", harbel2, "Harga Jual = ", harga2, "Maka Untung = ", uber2)
print(barang2, "Dengan Harga Beli = ", harbel3, "Harga Jual = ", harga3, "Maka Untung = ", uber3)
print("Maka Total Untung Bersih Dari Barang = ", totalUber)

print("Pengeluaran :")
print(minus1, "Rp = ", minus11)
print(minus2, "Rp = ", minus22)
print(minus3, "Rp = ", minus33)
print("Maka Total Pengeluaran = ", totalminus)

print("Untung Kotor Yang Telah Dikurangi Dengan Harga Beli Dan Pengeluaran Maka :")
print("Total Untung Bersih = ", totalUntungB)

print("========================================")

print("Terimakasih Telah Menggunakan Alat Ini")