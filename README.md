# Dinamik Web Kazıma (Scraping) ve Excel Aktarım Botu

Bu proje; JavaScript (React, Vue, Angular vb.) mimarileriyle kurulmuş, verileri sayfaya dinamik veya sonradan yükleyen modern web sitelerinden veri çekmek amacıyla geliştirilmiş profesyonel bir Web Scraper botudur. 

Geleneksel yöntemlerin (BeautifulSoup/Requests) yetersiz kaldığı "Sonraki Sayfa" (Pagination) butonlarına tıklama, dinamik elementleri bekleme ve tarayıcı simülasyonu gerektiren senaryolar için optimize edilmiştir.

##  Öne Çıkan Özellikler
* **Headless Tarayıcı Desteği:** Arka planda görünmez modda (`--headless`) çalışarak bilgisayar kaynaklarını tüketmez ve sunucu tabanlı (VPS/VDS) çalışmaya tam uyum sağlar.
* **Otomatik Sürücü Yönetimi:** `webdriver-manager` entegrasyonu sayesinde Chrome versiyon değişikliklerinden etkilenmez; uygun ChromeDriver'ı sisteme otomatik indirir ve yapılandırır.
* **Dinamik Sayfalama (Pagination):** Sayfa geçiş butonlarını CSS Selector'lar ile tespit ederek otomatik tıklar ve tüm veri bitene ya da limit sınıra ulaşana kadar kazımaya devam eder.
* **Asenkron Yükleme Yönetimi (`time.sleep` / Implicit Waits):** JavaScript elementlerinin DOM'a yüklenme sürelerini hesaba katarak bağlantı kopması veya element bulunamadı hatalarını engeller.
* **Doğrudan Excel Çıktısı (Openpyxl):** Çekilen yapılandırılmamış ham verileri Pandas DataFrame yapısına alır ve müşteriye teslime hazır, temiz bir `.xlsx` tablosuna dönüştürür.

##  Kullanılan Teknolojiler
* **Python 3.x**
* **Selenium WebDriver** (Tarayıcı Otomasyonu)
* **Webdriver Manager** (Otomatik Sürücü Yönetimi)
* **Pandas & Openpyxl** (Veri Yapılandırma ve Excel Aktarımı)

##  Kurulum ve Çalıştırma

1. **Projeyi bilgisayarınıza klonlayın veya indirin:**
   ```bash
   git clone [https://github.com/kullanici_adi/dynamic-web-scraper-selenium.git](https://github.com/kullanici_adi/dynamic-web-scraper-selenium.git)
   cd dynamic-web-scraper-selenium