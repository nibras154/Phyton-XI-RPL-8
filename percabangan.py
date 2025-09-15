usia=int(input("Masukkan Usia Anda:"))
if 0 <= usia <= 13:
    print("anak")
elif 14<= usia <= 24:
    print("Remaja")
elif 25<= usia <= 39:
    print("dewasa")
elif usia >= 50:
    print("Lansia")
else:
    print("usia tidak valid")