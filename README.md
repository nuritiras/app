Projenizi GitHub veya diğer platformlarda profesyonel bir şekilde sergilemeniz için hazırladığım `README.md` dosyası aşağıdadır. Bu dosya, projenin amacını, kurulumunu ve kullanılan teknolojileri net bir şekilde açıklar.

---

```markdown
# 🌙 Django Ramazan İmsakiyesi & Günlük Dua Uygulaması

Bu proje, **Pardus ETAP 23** ve diğer Linux tabanlı sistemlerde eğitim materyali olarak kullanılmak üzere tasarlanmış, Django web çatısı ile geliştirilmiş dinamik bir imsakiye uygulamasıdır. Kullanıcılara Ramazan ayı boyunca vakit takibi yapma ve her güne özel bir dua/hadis okuma imkanı sunar.

## 🚀 Özellikler
* **Dinamik İmsakiye Tablosu:** Django MVT yapısı kullanılarak oluşturulmuş veri yönetimi.
* **Günün Duası:** Her gün için farklılaşan motivasyonel içerik alanı.
* **Responsive Tasarım:** Bootstrap 5 kullanılarak mobil, tablet ve akıllı tahta (ETAP) uyumlu arayüz.
* **Tematik Görselleştirme:** Font Awesome ikonları ve Ramazan ruhuna uygun renk paleti.

## 🛠 Kullanılan Teknolojiler
* **Backend:** Python 3.x, Django
* **Frontend:** HTML5, CSS3, Bootstrap 5
* **İkon Seti:** Font Awesome 6
* **Platform:** Pardus ETAP / Linux / Windows / macOS

## 📋 Kurulum

1.  **Projeyi bilgisayarınıza indirin:**
    ```bash
    git clone [https://github.com/kullaniciadi/ramazan-imsakiyesi.git](https://github.com/kullaniciadi/ramazan-imsakiyesi.git)
    cd ramazan-imsakiyesi
    ```

2.  **Sanal ortam oluşturun ve aktif edin (Opsiyonel):**
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # Linux için
    # venv\Scripts\activate   # Windows için
    ```

3.  **Gerekli paketleri yükleyin:**
    ```bash
    pip install django
    ```

4.  **Veritabanını hazırlayın ve sunucuyu başlatın:**
    ```bash
    python manage.py migrate
    python manage.py runserver
    ```

5.  **Tarayıcınızdan erişin:**
    `http://127.0.0.1:8000/`

## 📁 Dosya Yapısı
* `views.py`: Veri sözlüklerinin tanımlandığı ve mantıksal işlemlerin yapıldığı katman.
* `urls.py`: Uygulama yönlendirmelerinin yapıldığı dosya.
* `templates/`: HTML arayüz dosyalarının bulunduğu klasör.

## 👨‍🏫 Eğitim Notu
Bu uygulama, öğrencilere Django'da **Context** aktarımını, **For döngüleri** ile tablo listelemeyi ve **Bootstrap Grid** sistemini öğretmek amacıyla geliştirilmiştir.

---
**Hazırlayan:** [Nuri TIRAŞ](https://nuritiras.com.tr)  
**Proje Amacı:** Pardus ETAP Django Eğitimleri

```

---

Bu `README.md` dosyasını projenizin ana dizinine ekleyebilirsiniz. Dosya içeriğine GitHub üzerinden doğrudan görsellerinizi de (ekran görüntülerini) eklememi ister misiniz?