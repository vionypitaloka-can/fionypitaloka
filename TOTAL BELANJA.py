
jumlah_item = int(input("Masukkan jumlah item belanja: "))

harga_list = []
for i in range(jumlah_item):
    harga = int(input(f"Masukkan harga item ke-{i+1}: "))
    harga_list.append(harga)

total = sum(harga_list)

if total >= 300000:
    diskon = total * 0.10
    total_akhir = total - diskon
else:
    diskon = 0
    total_akhir = total

print("\n===== RINCIAN BELANJA =====")
print("Daftar harga:", harga_list)
print("Total sebelum diskon:", total)
print("Diskon:", int(diskon))
print("Total Akhir:", int(total_akhir))