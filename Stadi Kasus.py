def cek_kalimat(teks):
    if teks[0].isupper() and teks.endswith('.'):
        print("Kalimat Sudah Benar")
    else:
        print("Kalimat Belum Benar")

print (cek_kalimat())    