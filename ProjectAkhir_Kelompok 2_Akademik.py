data_mahasiswa = []
daftar_kelas = set()

mata_kuliah = (
    "Algoritma dan Pemrograman",
    "Matematika Diskrit",
    "Pengantar Teknologi Informasi",
    "Sistem Operasi"
)

bobot_nilai = {
    "tugas": 0.30,
    "uts": 0.30,
    "uas": 0.40
}
    
def input_nim():
    while True:
        nim = input("Masukkan NIM (12 digit): ").strip()
        if nim == "":
            print("NIM tidak boleh kosong!")
        elif not nim.isdigit():
            print("NIM hanya boleh berisi angka!")
        elif len(nim) != 12:
            print("NIM harus tepat 12 digit!")
        else:
            return nim

def input_nama():
    while True:
        try:
            nama = input("Masukkan Nama: ")
            if nama.strip() == "":
                print("Nama tidak boleh kosong!")
            elif any(huruf.isdigit() for huruf in nama):
                print("Nama tidak boleh mengandung angka!")
            else:
                return nama.strip()
        except ValueError as e:
            print("Error:", e)

def input_nilai_valid(label):
    while True:
        try:
            nilai = float(input(f"Nilai {label}: "))
            if nilai < 0 or nilai > 100:
                print("Nilai harus antara 0 sampai 100!")
            else:
                return nilai
        except ValueError:
            print("Input harus berupa angka!")

def hitung_nilai(tugas, uts, uas):
    return (
        tugas * bobot_nilai["tugas"] +
        uts * bobot_nilai["uts"] +
        uas * bobot_nilai["uas"]
    )

def tentukan_predikat(nilai):
    if nilai >= 85:
        return "A"
    elif nilai >= 75:
        return "B"
    elif nilai >= 65:
        return "C"
    elif nilai >= 50:
        return "D"
    else:
        return "E"

def tambah_mahasiswa():
    nim = input_nim()
    for mhs in data_mahasiswa:
        if mhs["nim"] == nim:
            print("NIM sudah terdaftar!")
            return

    nama = input_nama()
    kelas = input("Masukkan Kelas: ").strip()
    while kelas == "":
        print("Kelas tidak boleh kosong!")
        kelas = input("Masukkan Kelas: ").strip()

    mahasiswa = {
        "nim": nim,
        "nama": nama,
        "kelas": kelas,
        "tugas": 0,
        "uts": 0,
        "uas": 0,
        "nilai": 0,
        "predikat": "-",
        "status": "Belum dinilai"
    }
    data_mahasiswa.append(mahasiswa)
    daftar_kelas.add(kelas)
    print("Mahasiswa berhasil ditambahkan!")

def tampil_mahasiswa():
    if len(data_mahasiswa) == 0:
        print("Data mahasiswa masih kosong.")
        return
    
    nomor = 1 
    for mhs in data_mahasiswa:
        print("----------------------------")
        print("Nomor    :", nomor)
        print("NIM      :", mhs["nim"])
        print("Nama     :", mhs["nama"])
        print("Kelas    :", mhs["kelas"])
        print("Nilai    :", mhs["nilai"])
        print("Predikat :", mhs["predikat"])
        print("Status   :", mhs["status"])
        nomor += 1

def cari_mahasiswa():
    print("\n===== CARI MAHASISWA =====")
    nim = input_nim()
    for mhs in data_mahasiswa:
        if mhs["nim"] == nim:
            print("\nData ditemukan!")
            print("NIM      :", mhs["nim"])
            print("Nama     :", mhs["nama"])
            print("Kelas    :", mhs["kelas"])
            print("Nilai    :", mhs["nilai"])
            print("Predikat :", mhs["predikat"])
            print("Status   :", mhs["status"])
            return
    print("Mahasiswa tidak ditemukan!")

def ubah_mahasiswa():
    print("\n===== UBAH DATA MAHASISWA =====")
    nim = input_nim()
    for mhs in data_mahasiswa:
        if mhs["nim"] == nim:
            print("Data mahasiswa ditemukan!")
            print("Nama lama :", mhs["nama"])
            print("Kelas lama:", mhs["kelas"])

            nama_baru = input_nama()
            kelas_baru = input("Masukkan kelas baru: ").strip()
            while kelas_baru == "":
                print("Kelas tidak boleh kosong!")
                kelas_baru = input("Masukkan kelas baru: ").strip()

            mhs["nama"] = nama_baru
            mhs["kelas"] = kelas_baru
            daftar_kelas.clear()
            for data in data_mahasiswa:
                daftar_kelas.add(data["kelas"])
            print("Data mahasiswa berhasil diperbarui!")
            return
    print("Mahasiswa tidak ditemukan!")

def hapus_mahasiswa():
    print("\n===== HAPUS DATA MAHASISWA =====")
    nim = input_nim()
    for mhs in data_mahasiswa:
        if mhs["nim"] == nim:
            print("Nama :", mhs["nama"])
            print("NIM  :", mhs["nim"])

            konfirmasi = input(
                "Yakin ingin menghapus? (ya/tidak): "
            ).lower()
            if konfirmasi == "ya":
                data_mahasiswa.remove(mhs)
                daftar_kelas.clear()
                for data in data_mahasiswa:
                    daftar_kelas.add(data["kelas"])
                print("Data mahasiswa berhasil dihapus!")
            else:
                print("Penghapusan dibatalkan.")
            return
    print("Mahasiswa tidak ditemukan!")

def input_nilai():
    print("\n===== INPUT NILAI MAHASISWA =====")
    nim = input_nim()
    ditemukan = False
    for mhs in data_mahasiswa:
        if mhs["nim"] == nim:
            ditemukan = True
            if mhs["status"] != "Belum dinilai":
                print("Mahasiswa sudah memiliki nilai!")
                print("Silakan gunakan menu Update Nilai.")
                return

            print("Nama:", mhs["nama"])
            tugas = input_nilai_valid("Tugas")
            uts = input_nilai_valid("UTS")
            uas = input_nilai_valid("UAS")
            nilai = hitung_nilai(tugas, uts, uas)
            predikat = tentukan_predikat(nilai)
            if nilai >= 65:
                status = "Lulus"
            else:
                status = "Tidak Lulus"

            mhs["tugas"] = tugas
            mhs["uts"] = uts
            mhs["uas"] = uas
            mhs["nilai"] = round(nilai, 2)
            mhs["predikat"] = predikat
            mhs["status"] = status
            print("\nNilai berhasil diinput!")
            print("Nilai Akhir :", round(nilai, 2))
            print("Predikat    :", predikat)
            print("Status      :", status)
            break
    if not ditemukan:
        print("Mahasiswa tidak ditemukan!")

def update_nilai():
    print("\n===== UPDATE NILAI MAHASISWA =====")
    nim = input_nim()
    ditemukan = False
    for mhs in data_mahasiswa:
        if mhs["nim"] == nim:
            ditemukan = True
            if mhs["status"] == "Belum dinilai":
                print("Mahasiswa belum memiliki nilai!")
                print("Silakan gunakan menu Input Nilai.")
                return

            print("Nama         :", mhs["nama"])
            print("Nilai Lama   :", mhs["nilai"])
            print("Predikat Lama:", mhs["predikat"])
            print("Status Lama  :", mhs["status"])

            print("\nMasukkan nilai baru:")
            tugas = input_nilai_valid("Tugas")
            uts = input_nilai_valid("UTS")
            uas = input_nilai_valid("UAS")
            nilai = hitung_nilai(tugas, uts, uas)
            predikat = tentukan_predikat(nilai)

            if nilai >= 65:
                status = "Lulus"
            else:
                status = "Tidak Lulus"

            mhs["tugas"] = tugas
            mhs["uts"] = uts
            mhs["uas"] = uas
            mhs["nilai"] = round(nilai, 2)
            mhs["predikat"] = predikat
            mhs["status"] = status

            print("\nNilai berhasil diperbarui!")
            print("Nilai Baru  :", round(nilai, 2))
            print("Predikat    :", predikat)
            print("Status      :", status)
            break
    if not ditemukan:
        print("Mahasiswa tidak ditemukan!")

def rekap_nilai():
    print("\n===== REKAP NILAI =====")
    if len(data_mahasiswa) == 0:
        print("Data mahasiswa kosong.")
        return

    ada_nilai = False
    for mhs in data_mahasiswa:
        if mhs["status"] != "Belum dinilai":
            ada_nilai = True
            print(
                mhs["nama"],
                "| Nilai:", mhs["nilai"],
                "| Predikat:", mhs["predikat"],
                "| Status:", mhs["status"]
            )

    if not ada_nilai:
        print("Belum ada mahasiswa yang memiliki nilai.")

def statistik_akademik():
    print("\n===== STATISTIK AKADEMIK =====")
    total = len(data_mahasiswa)
    lulus = 0
    tidak_lulus = 0
    belum_dinilai = 0
    total_nilai = 0
    jumlah_dinilai = 0

    for mhs in data_mahasiswa:
        if mhs["status"] == "Lulus":
            lulus += 1
            total_nilai += mhs["nilai"]
            jumlah_dinilai += 1
        elif mhs["status"] == "Tidak Lulus":
            tidak_lulus += 1
            total_nilai += mhs["nilai"]
            jumlah_dinilai += 1
        else:
            belum_dinilai += 1
    print("Total Mahasiswa     :", total)
    print("Jumlah Lulus        :", lulus)
    print("Jumlah Tidak Lulus  :", tidak_lulus)
    print("Belum Dinilai       :", belum_dinilai)

    if jumlah_dinilai > 0:
        rata = total_nilai / jumlah_dinilai
        print("Rata-rata Nilai    :", round(rata, 2))
    else:
        print("Belum ada nilai dihitung.")

def tampil_mata_kuliah():
    print("\n===== DAFTAR MATA KULIAH =====")
    nomor = 1
    for mata in mata_kuliah:
        print(nomor, ".", mata)
        nomor += 1

def tampil_kelas():
    print("\n===== DAFTAR KELAS =====")
    if len(daftar_kelas) == 0:
        print("Belum ada kelas terdaftar.")
    else:
        for kelas in sorted(daftar_kelas):
            print("-", kelas)
    print("Total kelas:", len(daftar_kelas))

def menu_admin():
    while True:
        print("\n===== MENU ADMIN =====")
        print("1. Tambah Mahasiswa")
        print("2. Tampilkan Mahasiswa")
        print("3. Cari Mahasiswa")
        print("4. Ubah Mahasiswa")
        print("5. Hapus Mahasiswa")
        print("6. Statistik Akademik")
        print("7. Daftar Mata Kuliah")
        print("8. Daftar Kelas")
        print("9. Rekap Nilai")
        print("0. Logout")

        pilih = input("Pilih menu: ")
        if pilih == "1":
            tambah_mahasiswa()
        elif pilih == "2":
            tampil_mahasiswa()
        elif pilih == "3":
            cari_mahasiswa()
        elif pilih == "4":
            ubah_mahasiswa()
        elif pilih == "5":
            hapus_mahasiswa()
        elif pilih == "6":
            statistik_akademik()
        elif pilih == "7":
            tampil_mata_kuliah()
        elif pilih == "8":
            tampil_kelas()
        elif pilih == "9":
            rekap_nilai()
        elif pilih == "0":
            print("Logout Admin.")
            break
        else:
            print("Pilihan tidak tersedia!")

def menu_dosen():
    while True:
        print("\n===== MENU DOSEN =====")
        print("1. Tampilkan Mahasiswa")
        print("2. Input Nilai")
        print("3. Update Nilai")
        print("4. Rekap Nilai")
        print("5. Daftar Mata Kuliah")
        print("0. Logout")

        pilih = input("Pilih menu: ")
        if pilih == "1":
            tampil_mahasiswa()
        elif pilih == "2":
            input_nilai()
        elif pilih == "3":
            update_nilai()
        elif pilih == "4":
            rekap_nilai()
        elif pilih == "5":
            tampil_mata_kuliah()
        elif pilih == "0":
            print("Logout Dosen.")
            break
        else:
            print("Pilihan tidak tersedia!")

def menu_mahasiswa(nim_login):
    while True:
        print("\n===== MENU MAHASISWA =====")
        print("1. Lihat Data Diri")
        print("2. Lihat Nilai")
        print("0. Logout")

        pilih = input("Pilih menu: ")
        if pilih == "1":
            print("\n===== DATA DIRI MAHASISWA =====")
            for mhs in data_mahasiswa:
                if mhs["nim"] == nim_login:
                    print("NIM   :", mhs["nim"])
                    print("Nama  :", mhs["nama"])
                    print("Kelas :", mhs["kelas"])
                    break

        elif pilih == "2":
            print("\n===== DATA NILAI MAHASISWA =====")
            for mhs in data_mahasiswa:
                if mhs["nim"] == nim_login:
                    print("NIM         :", mhs["nim"])
                    print("Nama        :", mhs["nama"])
                    print("Kelas       :", mhs["kelas"])
                    print("Nilai Tugas :", mhs["tugas"])
                    print("Nilai UTS   :", mhs["uts"])
                    print("Nilai UAS   :", mhs["uas"])
                    print("Nilai Akhir :", mhs["nilai"])
                    print("Predikat    :", mhs["predikat"])
                    print("Status      :", mhs["status"])                  
                    break

        elif pilih == "0":
            print("Logout Mahasiswa.")
            break
        else:
            print("Pilihan tidak tersedia!")

def login():
    while True:
        print("\n===== LOGIN SIAKAD =====")
        print("1. Admin")
        print("2. Dosen")
        print("3. Mahasiswa")
        print("0. Keluar")

        pilih = input("Pilih role: ")
        if pilih == "1":
            username = input("Username: ")
            password = input("Password: ")
            if username == "admin" and password == "admin123":
                menu_admin()
            else:
                print("Login gagal!")

        elif pilih == "2":
            username = input("Username: ")
            password = input("Password: ")
            if username == "dosen" and password == "dosen123":
                menu_dosen()
            else:
                print("Login gagal!")

        elif pilih == "3":
            nim = input("NIM: ")
            password = input("Password: ")
            ditemukan = False
            for mhs in data_mahasiswa:
                if mhs["nim"] == nim:
                    ditemukan = True
                    if password == nim[-3:]:
                        menu_mahasiswa(nim)
                    else:
                        print("Password salah! (gunakan 3 digit terakhir NIM)")
                    break
            if not ditemukan:
                print("NIM tidak terdaftar!")

        elif pilih == "0":
            print("Terima kasih telah menggunakan SIAKAD!")
            break
        else:
            print("Pilihan tidak tersedia!")
login()