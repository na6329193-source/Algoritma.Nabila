jumlah_mahasiswa = 3
total_nilai = 0

for i in range(1, jumlah_mahasiswa + 1):
    nilai = float(input(f"Masukkan nilai mahasiswa {i}: "))
    total_nilai += nilai

rata_rata = total_nilai / jumlah_mahasiswa

print("Rata-rata:", rata_rata)

if rata_rata >= 60:
    print("Keterangan: Lulus")
else:
    print("Keterangan: Tidak lulus")
    