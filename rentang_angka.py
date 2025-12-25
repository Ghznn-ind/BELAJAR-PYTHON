# Membuat Gabungan Area Rentang Angka Yang Lebih Komplek

print("Penghitungan Rentang Angka Yang Lebih Komplek")
print("\n",20*"=","\n")

# Perhitungan 1
# -----0+++++5-----8+++++11-----
input1 = float(input("Masukkan Nilai Yang\nLebih Besar Dari 0 Dan Lebih Kecil Dari 5\nAtau\nLebih Besar Dari 8 Dan Lebih Kecil Dari 11\n = "))

# Memeriksa Lebih Besar Dari 
# 0+++++ Dan 8+++++
isLebBer = (input1 > 0)
isLebBer2 = (input1 > 8)

# Memriksa Lebih Kecil Dari
# +++++5 Dan +++++11
isLebKec = (input1 < 5)
isLebKec2 = (input1 < 11)

# Menampilkan Hasil -----0+++++5-----8+++++11-----
print("\n",10*"=","\n")
isCorrect = (isLebBer and isLebKec or isLebBer2 and isLebKec2)
print("Hasil Dari -----0+++++5-----8+++++11----- = ", isCorrect)



# Perhitungan 2 
# +++++0-----5+++++8-----11+++++
print("\n",15*"=","\n")
input2 = float(input("Masukkan Nilai Yang\nLebih Kecil Dari 0 Dan Lebih Besar Dari 5\nAtau\nLebih Kecil Dari 8 Dan Lebih Besar Dari 11\n = "))

# Memeriksa Lebih Besar Dari
# 5+++++ Dan 11+++++
isLebBer1 = (input2 > 5)
isLebBer3 = (input2 > 11)

# Memriksa Lebih Kecil Dari
# +++++0 Dan +++++8
isLebKec1 = (input2 < 0)
isLebKec3 = (input2 < 8)

# Menampilkan Hasil +++++0-----5+++++8-----11+++++
print("\n",10*"=","\n")
isCorrect = (isLebBer or isLebKec and isLebBer2 or isLebKec2)
print("Hasil Dari +++++0-----5+++++8-----11+++++ = ", isCorrect)