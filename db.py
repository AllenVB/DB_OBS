import sqlite3



def veritabani_hazirla():
    baglanti = sqlite3.connect("okul.db")
    imlec = baglanti.cursor()

    imlec.execute("""
    CREATE TABLE IF NOT EXISTS ogrenciler (
        ogrenci_no INTEGER PRIMARY KEY,
        ogrenci_adi TEXT
    )
    """)

    imlec.execute("""
    CREATE TABLE IF NOT EXISTS dersNotlari (
        ogrenci_no INTEGER,
        matematik INTEGER DEFAULT 0,
        fizik INTEGER DEFAULT 0,
        kimya INTEGER DEFAULT 0,
        biyoloji INTEGER DEFAULT 0,
        FOREIGN KEY (ogrenci_no) REFERENCES ogrenciler(ogrenci_no)
    )
    """)

    baglanti.commit()
    baglanti.close()

def ogrenci_ekle(no, ad):
    baglanti = sqlite3.connect("okul.db")
    imlec = baglanti.cursor()

    imlec.execute("INSERT INTO ogrenciler (ogrenci_no, ogrenci_adi) VALUES (?, ?)", (no, ad))
    imlec.execute("INSERT INTO dersNotlari (ogrenci_no) VALUES (?)", (no,))

    baglanti.commit()
    baglanti.close()
    print(f" {ad} eklendi, notlar 0 olarak ayarlandı.")

def ogrencileri_listele():
    baglanti = sqlite3.connect("okul.db")
    imlec = baglanti.cursor()

    imlec.execute("""
    SELECT o.ogrenci_no, o.ogrenci_adi, d.matematik, d.fizik, d.kimya, d.biyoloji,
           (d.matematik + d.fizik + d.kimya + d.biyoloji)/4.0 AS ortalama
    FROM ogrenciler o
    JOIN dersNotlari d ON o.ogrenci_no = d.ogrenci_no
    """)
    kayitlar = imlec.fetchall()

    if not kayitlar:
        print("\n Hiç öğrenci bulunamadı!")
        baglanti.close()
        return

    print("\n--- Öğrenci Listesi ---")
    toplam_ortalama = 0
    for k in kayitlar:
        ortalama = k[6]
        toplam_ortalama += ortalama
        durum = "Geçti" if ortalama >= 50 else "Kaldı"
        print(f"No: {k[0]}, Ad: {k[1]}, Matematik: {k[2]}, Fizik: {k[3]}, Kimya: {k[4]}, Biyoloji: {k[5]}, Ortalama: {ortalama:.2f}, Durum: {durum}")

    sinif_ortalama = toplam_ortalama / len(kayitlar)
    print(f"\n Sınıf Ortalaması: {sinif_ortalama:.2f}")

    baglanti.close()

def not_guncelle(no, ders, yeni_not):
    baglanti = sqlite3.connect("okul.db")
    imlec = baglanti.cursor()

    imlec.execute(f"UPDATE dersNotlari SET {ders}=? WHERE ogrenci_no=?", (yeni_not, no))

    baglanti.commit()
    baglanti.close()
    print(f" {no} numaralı öğrencinin {ders} notu {yeni_not} olarak güncellendi.")

def ogrenci_sil(no):
    baglanti = sqlite3.connect("okul.db")
    imlec = baglanti.cursor()

    imlec.execute("DELETE FROM dersNotlari WHERE ogrenci_no=?", (no,))
    imlec.execute("DELETE FROM ogrenciler WHERE ogrenci_no=?", (no,))

    baglanti.commit()
    baglanti.close()
    print(f" {no} numaralı öğrenci silindi.")

def menu():
    veritabani_hazirla()

    while True:
        print("\n--- Öğrenci Bilgi Sistemi ---")
        print("1 - Öğrenci Ekle")
        print("2 - Öğrencileri Listele")
        print("3 - Not Güncelle")
        print("4 - Öğrenci Sil")
        print("5 - Çıkış")

        secim = input("Seçiminiz: ")

        if secim == "1":
            no = int(input("Öğrenci No: "))
            ad = input("Öğrenci Adı: ")
            ogrenci_ekle(no, ad)

        elif secim == "2":
            ogrencileri_listele()

        elif secim == "3":
            no = int(input("Öğrenci No: "))
            ders = input("Ders adı (matematik/fizik/kimya/biyoloji): ").lower()
            yeni_not = int(input("Yeni Not: "))
            not_guncelle(no, ders, yeni_not)

        elif secim == "4":
            no = int(input("Silinecek Öğrenci No: "))
            ogrenci_sil(no)

        elif secim == "5":
            print("Çıkılıyor...")
            break
        else:
            print("⚠️ Geçersiz seçim!")

menu()
