print("========== KASIR SEDERHANA ==========")

# Cek stok dari barang
airPutih = int(input("Stok Air Putih = "))
tehBotol = int(input("Stok Teh Botol = "))
mieInstan = int(input("Stok Mie Instan = "))
sembako = int(input("Stok Sembako = "))
snack = int(input("Stok Snack = "))
permen = int(input("Stok Permen = "))

print("========== STOK AWAL ==========")

# Tampilkan stok
print("Stok Awal Air Putih = ", airPutih)
print("Stok Awal Teh Botol = ", tehBotol)
print("Stok Awal Mie Instan = ", mieInstan)
print("Stok Awal Sembako = ", sembako)
print("Stok Awal Snack = ", snack)
print("Stok Awal Permen = ", permen)

# Harga barang
harAirPutih = 3.000
harTehBotol = 5.000
harMieInstan = 4.000
harSembako = 15.000
harSnack = 8.000
harPermen = 1.000

print("========== HARGA BARANG ==========")

# Tampilkan Harga Barang
print("Harga Air Putih = Rp", harAirPutih)
print("Harga Teh Botol = Rp", harTehBotol)
print("Harga Mie Instan = Rp", harMieInstan)
print("Harga Sembako = Rp", harSembako)
print("Harga Snack = Rp", harSnack)
print("Harga Permen = Rp", harPermen)

# Total uang modal awal
modal1 = harAirPutih*airPutih
modal2 = harTehBotol*tehBotol
modal3 = harMieInstan*mieInstan
modal4 = harSembako*sembako
modal5 = harSnack*snack
modal6 = harPermen*permen
totalmodal = modal1+modal2+modal3+modal4+modal5+modal6

print("========== TOTAL MODAL ==========")

# Tampilkan Total Modal
print("Total Modal Air Putih = Rp", modal1)
print("Total Uang Teh Botol = Rp", modal2)
print("Total Uang Mie Instan = Rp", modal3)
print("Total Uang Sembako = Rp", modal4)
print("Total Uang Snack = Rp", modal5)
print("Total Uang Permen = Rp", modal6)
print("Total Modal Semua Barang = Rp", totalmodal)

print("========== BARANG TERJUAL ==========")

# Terjual
airPutihJual = int(input("Air Putih Yang Terjual = "))
tehJual = int(input("Teh Botol Yang Terjual = "))
mieJual = int(input("Mie Intan Yang Terjual = "))
sembakoJual = int(input("Sembako Yang Terjual = "))
snackJual = int(input("Snack Yang Terjual = "))
permenJual = int(input("Permen Yang Terjual = "))

# Sisa Stok
sisaAir = airPutih-airPutihJual
sisaTeh = tehBotol-tehJual
sisaMie = mieInstan-mieJual
sisaSembako = sembako-sembakoJual
sisaSnack = snack-snackJual
sisaPermen = permen-permenJual

print("========== SISA STOK ==========")

# Tampilkan Sisa Stok
print("Sisa Stok Air Putih = ", sisaAir)
print("Sisa Stok Teh Botol = ", sisaTeh)
print("Sisa Stok Air Mie Instan = ", sisaMie)
print("Sisa Stok Air Sembako = ", sisaSembako)
print("Sisa Stok Air Snack = ", sisaSnack)
print("Sisa Stok Air Permen = ", sisaPermen)

# Uang Untung
untung1 = harAirPutih+sisaAir
untung2 = harTehBotol+sisaTeh
untung3 = harMieInstan+sisaMie
untung4 = harSembako+sisaSembako
untung5 = harSnack+sisaSnack
untung6 = harPermen+sisaPermen
totalUntung = untung1+untung2+untung3+untung4+untung5+untung6

print("========== KEUNTUNGAN ==========")

# Tampilkan keuntungan
print("Untung Air Putih = Rp", untung1)
print("Untung Teh Botol = Rp", untung2)
print("Untung Mie Instan = Rp", untung3)
print("Untung Sembako = Rp", untung4)
print("Untung Snack = Rp", untung5)
print("Untung Permen = Rp", untung6)
print("Total Untung Bersih = Rp", totalUntung)

print("Terimakasih Telah Menggunakan Projek 1 Beta :)")