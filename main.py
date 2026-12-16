
stok = {}

while True:
    print("\n--- STOK TAKİP SİSTEMİ ---")
    print("1. Ürün Ekle")
    print("2. Stok Güncelle")
    print("3. Stokları Listele")
    print("4. Çıkış")

    secim = input("Seçiminiz: ")

    if secim == "1":
        urun = input("Ürün adı: ")
        miktar = int(input("Ürün miktarı: "))
        stok[urun] = miktar
        print("Ürün eklendi.")

    elif secim == "2":
        urun = input("Güncellenecek ürün: ")

        if urun in stok:
            miktar = int(input("Yeni stok miktarı: "))
            stok[urun] = miktar
            print("Stok güncellendi.")
        else:
            print("Ürün bulunamadı.")

    elif secim == "3":
        for urun, miktar in stok.items():
            print(urun, ":", miktar)

            if miktar < 5:
                print("UYARI: Stok miktarı az!")

    elif secim == "4":
        print("Program sonlandırıldı.")
        break

    else:
        print("Geçersiz seçim!")
