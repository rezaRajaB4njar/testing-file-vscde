# # Waktu tempuh bermobil dalam detik
# total_waktu_bermobil = 15436

# # Menghitung jam, sisa detik, menit, dan detik akhir
# mobil_jam = total_waktu_bermobil / 3600
# mobil_sisa_jam = total_waktu_bermobil % 3600
# mobil_menit = mobil_sisa_jam // 60
# mobil_detik = mobil_sisa_jam % 60

# print("Perjalanan Bermobil:")
# print(f"Jam   : {mobil_jam}")
# print(f"Menit : {mobil_menit}")
# print(f"Detik : {mobil_detik}")

# bagian 3
# a = 20
# b = 67
# c = a * b
# print(c)

# format hasil titik
# x = 67.537738
# print(format(x,'.2f'))

# #format hasil koma
# v = 8458676
# print('{:,}'.format(v))

# #format hasil persen
# e = 0.75
# print('{:.1%}'.format(e))

# x = 16
# y = 5
# print(x > y)
# lulus_ujian = True
# kd_lulus = False
# print(lulus_ujian or kd_lulus)

# umur = int(input("masukkan umurr="))
# if umur > 85:
#     print("tua")

# a = 20
# b = 10
# c = 10

# print(a > b )
# print(b == c)
# print(a != c)
# print((b==c)and(a>b))
# print((a<b)or(b!=c),type(a<b))

# a = 7
# b = 3
# c = a + 2 - 67**4 * 69 / 6
# print (format(c,'.2f'))

# m = input("nama")
# n = float(input("nilai"))

# print(m)
# if n >= 80:
#     print("a")
# elif 75 <= n <80:
#     print("b")
# elif n <= 60 :
#     print("c")
# else:
#     print("gk ada",n)


# k = "indo"
# for i in k:
#     print(i)


# k = "indo","ne","sia"
# for wi in k:
#     print(wi)

# u = [10,5,8,12,8,6,15]
# jumlsh = 5
# for i in u:
#     jumlsh = jumlsh + i
# print(jumlsh)

# nama = ["indo","ne","sia"]
# for i in nama:
#     for n in range (3):
#         print("jokowi",i,"wiwok")
#         print()

# n = [10,5,8,12,8,6,15]
# for i in n:
#     if i < 10:
#         break
#     print("dda",i,"\u00b0")

# mahasiswa = input("nama=")
# nilai = int(input("nilai="))
# print(mahasiswa)
# if nilai >= 85:
#     print("A")
# elif 75 <= nilai < 85:
#     print("B+")
# elif 60 <= nilai < 75:
#     print("B")
# elif nilai < 60:
#     print("bc")
# else:
#     print("berarti C atau kebawah")

# print("=")

# mahasiswa = input("nama=")
# nilai = int(input("nilai="))
# print(mahasiswa)
# if nilai >= 85:
#     print(nilai,"A")
# elif 75 <= nilai < 85:
#     print(nilai,"B+")
# elif 60 <= nilai < 75:
#     print(nilai,"B")
# elif 50 <= nilai < 60:
#     print(nilai,"d")
# else:
#     print(nilai,"berarti e atau kebawah")

# nilai = 2.4
# if nilai >= 4.0:
#     print("nilai anda", nilai, "berarti A")
# elif 3.5 <= nilai < 4.0:
#     print("nilai anda", nilai, "berarti B+")
# elif 3.0 <= nilai < 3.5:
#     print("nilai anda", nilai, "berarti B")
# elif 2.5 <= nilai < 3.0:
#     print("nilai anda", nilai, "berarti c")
# else:
#     print("nilai anda", nilai, "berarti C atau kebawah")
#     print("selamat belajar")

# batas_angka = 7
# jumlah = 1
# i = 1

# print("Angka yang akan dijumlah: ")
# while i <= batas_angka:
#     print(i)
#     jumlah = jumlah + i
#     i = i + 1

# print("Jumlah =", jumlah)




total = 0.0
i = 0

masukan = input("Masukkan angka atau tekan ENTER untuk keluar : ")
while masukan != "":
    angka = float(masukan)
    total = total + angka
    i = i + 1
    masukan = input("Masukkan angka atau tekan ENTER untuk keluar : ")

if i > 0:
    rerata = total / i
    print("Jumlah masukan :", i)
    print("Total masukan :", format(total, '.2f'))
    print("Rerata masukan :", format(rerata, '.2f'))
else:
    print("Tidak ada angka yang dimasukkan.")

total = 0.0
i = 0

opsi = input("Tekan y/Y jika saudara ingin memasukkan angka lagi : ")
while opsi == "y" or opsi == "Y":
    angka = float(input("masukan angka: "))
    total = total + angka
    i = i + 1
    opsi = input("Tekan Y jika saudara ingin memasukkan angka lagi : ")

if i > 0:
    rerata = total / i
    print("Jumlah masukan :", i)
    print("Total masukan :", format(total, '.2f'))
    print("Rerata masukan :", format(rerata, '.2f'))
else:
    print("Tidak ada angka yang dimasukkan.")
