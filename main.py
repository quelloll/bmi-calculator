NAMA_FILE = "data_bmi.txt"


class Orang:
    def __init__(self, nama, berat, tinggi):
        self.nama = nama
        self.__berat = berat      
        self.__tinggi = tinggi   

    
    def get_berat(self):
        return self.__berat

    def get_tinggi(self):
        return self.__tinggi

    def hitung_bmi(self):
        tinggi_meter = self.__tinggi / 100
        bmi = self.__berat / (tinggi_meter * tinggi_meter)
        return round(bmi, 1)

    def kategori(self):
        bmi = self.hitung_bmi()
        if bmi < 18.5:
            return "Kurus"
        elif bmi < 25:
            return "Normal"
        elif bmi < 30:
            return "Gemuk"
        else:
            return "Obesitas"



def input_angka(pesan):
    # minta input angka sampai user mengisi dengan benar
    while True:
        try:
            angka = float(input(pesan))
            if angka <= 0:
                print("Angka harus lebih dari 0!")
            else:
                return angka
        except ValueError:
            print("Input harus berupa angka, coba lagi.")


def tambah_data(daftar):
    nama = input("Nama: ")
    berat = input_angka("Berat badan (kg): ")
    tinggi = input_angka("Tinggi badan (cm): ")

    orang = Orang(nama, berat, tinggi)
    daftar.append(orang)

    print("\nHasil BMI", orang.nama, "=", orang.hitung_bmi(), "(" + orang.kategori() + ")")


def tampilkan_data(daftar):
    if len(daftar) == 0:
        print("Belum ada data.")
        return

    print("\nNo | Nama | Berat | Tinggi | BMI | Kategori")
    nomor = 1
    for orang in daftar:
        print(nomor, "|", orang.nama, "|", orang.get_berat(), "|",
              orang.get_tinggi(), "|", orang.hitung_bmi(), "|", orang.kategori())
        nomor += 1


def linear_search(daftar, nama_dicari):
    # cek satu per satu dari awal sampai akhir
    for orang in daftar:
        if orang.nama.lower() == nama_dicari.lower():
            return orang
    return None


def bubble_sort(daftar):
    # urutkan dari BMI terkecil ke terbesar
    n = len(daftar)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if daftar[j].hitung_bmi() > daftar[j + 1].hitung_bmi():
                # tukar posisi
                temp = daftar[j]
                daftar[j] = daftar[j + 1]
                daftar[j + 1] = temp
    return daftar


def simpan_file(daftar):
    try:
        file = open(NAMA_FILE, "w")
        for orang in daftar:
            baris = orang.nama + "," + str(orang.get_berat()) + "," + str(orang.get_tinggi())
            file.write(baris + "\n")
        file.close()
        print("Data berhasil disimpan ke", NAMA_FILE)
    except Exception as e:
        print("Gagal menyimpan file:", e)


def baca_file():
    daftar = []
    try:
        file = open(NAMA_FILE, "r")
        for baris in file:
            bagian = baris.strip().split(",")
            if len(bagian) == 3:
                orang = Orang(bagian[0], float(bagian[1]), float(bagian[2]))
                daftar.append(orang)
        file.close()
        print("Data lama berhasil dibaca:", len(daftar), "data")
    except FileNotFoundError:
        print("File data belum ada, mulai dari kosong.")
    except ValueError:
        print("Ada data di file yang formatnya salah.")
    return daftar


# ---------- PROGRAM UTAMA ----------
def main():
    daftar = baca_file()

    while True:
        print("\n===== BMI CALCULATOR =====")
        print("1. Tambah data & hitung BMI")
        print("2. Lihat semua data")
        print("3. Cari data berdasarkan nama")
        print("4. Urutkan data berdasarkan BMI")
        print("5. Simpan data ke file")
        print("6. Keluar")

        pilihan = input("Pilih menu (1-6): ")

        if pilihan == "1":
            tambah_data(daftar)
        elif pilihan == "2":
            tampilkan_data(daftar)
        elif pilihan == "3":
            nama = input("Masukkan nama yang dicari: ")
            hasil = linear_search(daftar, nama)
            if hasil is None:
                print("Data tidak ditemukan.")
            else:
                print(hasil.nama, "- BMI:", hasil.hitung_bmi(), "(" + hasil.kategori() + ")")
        elif pilihan == "4":
            daftar = bubble_sort(daftar)
            print("Data sudah diurutkan.")
            tampilkan_data(daftar)
        elif pilihan == "5":
            simpan_file(daftar)
        elif pilihan == "6":
            simpan_file(daftar)
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak ada, coba lagi.")


main()