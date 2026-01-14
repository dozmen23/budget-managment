# Proje Veri Doğrulama (Validation) Analiz Raporu

**Tarih:** 06 Ocak 2026
**Kapsam:** UI ve Service katmanları arasındaki veri doğrulama mekanizmaları.

## 1. Genel Bakış

Proje, **Servis Tabanlı Doğrulama (Service-Layer Validation)** yaklaşımını benimsemiştir. Grafiksel Kullanıcı Arayüzü (GUI) katmanı, iş mantığından arındırılmış olup, veri doğrulama sorumluluğunu arka plandaki servis sınıflarına (`IncomeService`, `AuthService` vb.) devretmektedir.

*   **Veri Akışı:** Kullanıcı arayüzden veri girer -> UI sınıfı veriyi ham haliyle (raw) servise iletir.
*   **Kontrol:** Servis sınıfı; veri tipi, formatı ve mantıksal tutarlılığı kontrol eder.
*   **Geri Bildirim:** Servis işlem sonucunu `(Basarili mi, Mesaj)` formatında döndürür. Başarısızlık durumunda UI katmanı, dönen hata mesajını `messagebox.showerror` aracılığıyla kullanıcıya gösterir.

Bu yapı, "Separation of Concerns" (İlgi Alanlarının Ayrımı) prensibine uygun olarak, doğrulama mantığının tek bir yerde (serviste) toplanmasını ve merkezi olarak yönetilmesini sağlar.

## 2. Validation Tablosu

Aşağıdaki tablo, uygulamanın çeşitli ekranlarında gerçekleştirilen veri kontrollerini özetlemektedir:

| Pencere (UI) | Girdi Alanı | Kontrol Türü & Kriterler | Hata Bildirimi |
| :--- | :--- | :--- | :--- |
| **RegisterWindow** | Kullanıcı Adı | **Zorunlu Alan:** Boş bırakılamaz.<br>**Benzersizlik:** Veritabanında aynı isimde kullanıcı olamaz. | Popup (Hata Mesajı) |
| **RegisterWindow** | Şifre | **Güçlü Şifre:** En az 8 karakter.<br>**Karmaşıklık:** En az 1 harf ve 1 rakam içermeli.<br>**Eşleşme:** Şifre tekrarı ile birebir aynı olmalı. | **Canlı (Visual):** Renkli etiketler (Yeşil/Kırmızı)<br>**Popup:** Kayıt anında bloklama |
| **LoginWindow** | Tümü | **Zorunlu Alan:** Boş bırakılamaz.<br>**Doğruluk:** Kullanıcı adı ve şifre kombinasyonu DB ile eşleşmeli. | Popup (Hata Mesajı) |
| **IncomeView** | Başlık (Title) | **Zorunlu Alan:** Boş bırakılmaz. | Popup (Hata Mesajı) |
| **IncomeView** | Tutar (Amount) | **Sayısal Değer:** Harf içeremez ('10.5' geçerli, '10a' geçersiz).<br>**Mantıksal:** 0'dan büyük pozitif sayı olmalı. | Popup (Hata Mesajı) |
| **IncomeView** | Tarih | **Format:** YYYY-MM-DD formatında geçerli bir tarih olmalı (Örn: 2023-02-30 geçersiz). | Popup (Hata Mesajı) |
| **ExpenseView** | Tutar (Amount) | **Sayısal & Mantıksal:** Pozitif sayı kontrolü. | Popup (Hata Mesajı) |
| **ExpenseView** | Kategori | **Varsayılan:** Boş bırakılırsa otomatik olarak "Other" atanır. | - (Otomatik Düzeltme) |

## 3. Kod Örneği

Aşağıdaki kod parçası, projedeki **savunmacı programlama (defensive programming)** yaklaşımını en iyi yansıtan örneklerden biri olan `IncomeService.add_income` metodundan alınmıştır. Bu fonksiyon, veritabanına erişmeden önce tüm olası hatalı girişleri yakalar.

**Dosya:** `services/income_service.py`

```python
def add_income(self, ... amount_str: str, ...):
    # 1. Başlık Kontrolü (Boşluklar temizlenir, boş ise reddedilir)
    title = (title_str or "").strip()
    if not title:
        return False, t("err_title_required")

    # 2. Tutar Kontrolü (Sayısal dönüşüm ve Mantıksal kontrol)
    try:
        # Virgül varsa noktaya çevirir ve float dener
        amount = float((amount_str or "").replace(",", ".").strip())
    except ValueError:
        return False, t("err_amount_numeric") # Sayı değilse hata

    if amount <= 0:
        return False, t("err_amount_positive") # Negatif veya sıfır ise hata

    # ... (Tarih ve Tip kontrolleri devam eder) ...
    
    # Tüm kontroller geçerse veritabanına kayıt yapılır
    return True, t("msg_income_added")
```

**Neden Güvenli?**
1.  **Tip Dönüştürme:** `float()` çevrimi `try-except` bloğu ile korunarak programın çökmesi (crash) engellenmiştir.
2.  **Veri Temizliği:** `.strip()` ve `.replace(",", ".")` kullanılarak kullanıcı hataları (örn: " 100 " veya "100,50") tolere edilmiştir.
3.  **Erken Dönüş (Early Return):** Hata tespit edildiği anda işlem durdurulur, veritabanına gereksiz bağlantı açılmaz.

## 4. Geliştirme Önerileri

Mevcut analiz sonucunda tespit edilen geliştirmeye açık noktalar:

*   **Tarih Seçici (Date Picker):** Şu an tarih alanları metin (String) olarak girilmektedir. Kullanıcı hatalarını azaltmak için `tkcalendar` gibi bir takvim bileşeni entegre edilebilir.
*   **Input Masking:** Tutar alanlarına sadece rakam girilmesine izin veren (harf basılmasını engelleyen) bir UI kısıtlaması eklenebilir. Mevcut yapıda kullanıcı harfe bastıktan sonra "Kaydet" dediğinde hata almaktadır; harfe basılması en baştan engellenebilir.
