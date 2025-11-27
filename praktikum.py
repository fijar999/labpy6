# Program Daftar Nilai Mahasiswa (versi dengan validasi input)

data_mahasiswa = {}

# memvalidasi input angka
def input_angka(pesan):
    while True:
        try:
            angka = float(input(pesan))
            return angka
        except ValueError:
            print("Input harus berupa angka! Silakan coba lagi.\n")

# menambah data mahasiswa
def tambah():
    nama = input("Masukkan nama: ")
    while True:
        try:
            nim = int(input("Masukkan NIM: "))
            break
        except ValueError:
            print("NIM harus berupa angka! Silakan coba lagi.\n")
    
    nilai_tugas = input_angka("Masukkan nilai Tugas: ")
    nilai_uts = input_angka("Masukkan nilai UTS: ")
    nilai_uas = input_angka("Masukkan nilai UAS: ")

    data_mahasiswa[nama] = {
        'NIM': nim,
        'Nilai Tugas': nilai_tugas,
        'Nilai UTS': nilai_uts,
        'Nilai UAS': nilai_uas
    }
    print(f"\nData {nama} berhasil ditambahkan!\n")

# menampilkan data
def tampilkan():
    if data_mahasiswa:
        print("\nDaftar Nilai Mahasiswa:")
        print("="*55)
        for nama, info in data_mahasiswa.items():
            print(f"Nama         : {nama}")
            print(f"NIM          : {info['NIM']}")
            print(f"Nilai Tugas  : {info['Nilai Tugas']}")
            print(f"Nilai UTS    : {info['Nilai UTS']}")
            print(f"Nilai UAS    : {info['Nilai UAS']}")
            print("-"*55)
    else:
        print("\nBelum ada data mahasiswa.\n")

# menghapus data
def hapus(nama):
    if nama in data_mahasiswa:
        del data_mahasiswa[nama]
        print(f"Data {nama} berhasil dihapus!\n")
    else:
        print(f"Data {nama} tidak ditemukan.\n")

# mengubah data
def ubah(nama):
    if nama in data_mahasiswa:
        print(f"\nUbah data untuk {nama}:")
        while True:
            try:
                nim_baru = int(input("Masukkan NIM baru: "))
                break
            except ValueError:
                print("NIM harus berupa angka! Silakan coba lagi.\n")

        nilai_tugas_baru = input_angka("Masukkan nilai Tugas baru: ")
        nilai_uts_baru = input_angka("Masukkan nilai UTS baru: ")
        nilai_uas_baru = input_angka("Masukkan nilai UAS baru: ")

        data_mahasiswa[nama]['NIM'] = nim_baru
        data_mahasiswa[nama]['Nilai Tugas'] = nilai_tugas_baru
        data_mahasiswa[nama]['Nilai UTS'] = nilai_uts_baru
        data_mahasiswa[nama]['Nilai UAS'] = nilai_uas_baru
        print(f"\nData {nama} berhasil diubah!\n")
    else:
        print(f"Data {nama} tidak ditemukan.\n")

# Menu utama
while True:
    print("="*55)
    print("Menu:")
    print("1. Tambah Data")
    print("2. Tampilkan Data")
    print("3. Hapus Data")
    print("4. Ubah Data")
    print("5. Keluar")
    print("="*55)
    
    pilihan = input("Pilih menu (1-5): ")

    if pilihan == "1":
        tambah()
    elif pilihan == "2":
        tampilkan()
    elif pilihan == "3":
        nama = input("Masukkan nama yang akan dihapus: ")
        hapus(nama)
    elif pilihan == "4":
        nama = input("Masukkan nama yang akan diubah: ")
        ubah(nama)
    elif pilihan == "5":
        print("Program selesai. Terima kasih!")
        break
    else:
        print("Pilihan tidak valid, silakan coba lagi.\n")
