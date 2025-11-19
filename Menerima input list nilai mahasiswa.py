
nilai_input = input("Masukkan nilai (pisahkan dengan koma): ")

nilai_list = [int(n.strip() for n in nilai_input. split(","))]

for n in nilai_list:
    if n >= 85:
        kategori = 'A'
    elif n >= 70:
        kategori = 'B'
    elif n >= 55:
        kategori = 'C'
    elif n >= 40:
        kategori = 'D'
    else:
        katyegori = 'E'
    
    print(f"Nilai: {n}, kategori: {kategori}")