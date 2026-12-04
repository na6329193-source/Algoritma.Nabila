ulang="y"
while ulang =="y":
    #judul
    print("==========perkir kendaraan========")
    #input
    jenis=input("masukkan nama kendaraan(sepeda motor/mobil/bus) :")
    waktu=int(input("masukkan waktu parkir(jam):"))
    #percabangan 
    if jenis.lower()=="sepeda motor" or jenis.lower() =="motor" :
        tarif=2000
    elif jenis.lower() == "mobil" :
        tarif= 5000
    elif jenis.lower() == "bus" :
        tarif= 10000
    else :
        tarif=0
    #rumus sebelum ada biaya tambahan
    biaya = tarif * waktu
    #percabangan biaya tambahan
    if waktu > 5:
        tambahan = 5000
    else:
        tambahan =0
    #rumus sesudah ada biaya tambahan
    totalakhir = biaya + tambahan
    # output
    print("jenis kendaran :",jenis)
    print("lama waktu parkir :",waktu,"jam")
    print("tarif per jam :", tarif)
    print("biaya parkir :", biaya)
    print("biaya tambahan :", tambahan)
    print("total pembayaran :", totalakhir)
    #while perulangan
    ulang= input("ingin melakukan pembayaran parkir lagi? (y/t) :").lower()
# di luar while
print("anda keluar")
