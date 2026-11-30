#Nama : Shella Nazeela Saputra
#NIM : 2609116018
#Kelas : Sistem Informasi A'26

from prettytable import prettytable

Data_buku = [
    ["B1", "Pemrograman Python", "Shelly", 2020, 5],
    ["B2", "Data Science dengan Python", "Najel", 2021, 3],
    ["B3", "Cara jadi usahawan sampai miliader", "ngimpi", 2027, 8],
    ["B4", "cara cepat belajar kebut semalam buat uas","mahasiswa abadi",2040, 10],
    ["B5", "Keluar dari wni dengan dana seadanya", "oke gas", 2025, 2]
]

def Cari_buku(kode_buku):
    for i in range(len(Data_buku)):
        if Data_buku[i][0] == kode_buku:
            return i
    return -1

def tampilkan_buku():
    print("======= Daftar Buku =======")

    if not Data_buku:
        print("buku yang kamu mau gak ada.")
        return
    
    tabel = prettytable.PrettyTable()
    tabel.field_names = ["Kode Buku", "Judul Buku", "Pengarang", "Tahun Terbit", "Jumlah Stok"]
    for buku in Data_buku:
        tabel.add_row(buku)
    print(tabel)
