def persegi_panjang(panjang,lebar):
    luas=panjang * lebar
    keliling = 2*(panjang+lebar)
    return luas,keliling

luas,keliling=persegi_panjang(10,5)
print("luas persegi panjang:",luas)
print("keliling persegi panjang:",keliling)