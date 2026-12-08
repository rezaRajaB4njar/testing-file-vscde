nama_klien = input("Masukkan Nama Klien                   : ")
tipe_proyek = input('Masukkan Tipe Proyek ("Logo"/"Website"): ')
jumlah_revisi = int(input("Masukkan Jumlah Revisi               : "))
 
tipe = tipe_proyek.strip().lower()
 
tipe_valid = True
biaya_dasar = 0
jumlah_revisi_ekstra = 0
total_biaya_revisi_ekstra = 0
 
if tipe == "logo":
    biaya_dasar = 2000000
    if jumlah_revisi > 3:
        jumlah_revisi_ekstra = jumlah_revisi - 3
        total_biaya_revisi_ekstra = jumlah_revisi_ekstra * 250000
    else:
        jumlah_revisi_ekstra = 0
        total_biaya_revisi_ekstra = 0
elif tipe == "website":
    biaya_dasar = 8000000
    if jumlah_revisi > 5:
        jumlah_revisi_ekstra = jumlah_revisi - 5
        total_biaya_revisi_ekstra = jumlah_revisi_ekstra * 700000
    else:
        jumlah_revisi_ekstra = 0
        total_biaya_revisi_ekstra = 0
else:
    tipe_valid = False
 
if tipe_valid:
    total_tagihan_akhir = biaya_dasar + total_biaya_revisi_ekstra
 
    rp_dasar = "Rp " + f"{biaya_dasar:,}".replace(",", ".")
    rp_revisi = "Rp " + f"{total_biaya_revisi_ekstra:,}".replace(",", ".")
    rp_total = "Rp " + f"{total_tagihan_akhir:,}".replace(",", ".")
 
    print()
    print("========== RINCIAN BIAYA PROYEK ==========")
    print("Nama Klien                : ", nama_klien)
    print("Tipe Proyek               : ", tipe_proyek.strip().title())
    print("Biaya Dasar Proyek        : ", rp_dasar)
    print("Jumlah Revisi Ekstra      : ", jumlah_revisi_ekstra, "revisi")
    print("Total Biaya Revisi Ekstra : ", rp_revisi)
    print("Total Tagihan Akhir       : ", rp_total)
    print("==========================================")
else:
    print()
    print('Tipe Proyek tidak valid! Masukkan "Logo" atau "Website".')