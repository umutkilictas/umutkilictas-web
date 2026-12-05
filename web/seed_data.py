"""
Idempotent seed helper used by both migration 0002 and `manage.py seed_content`.
Populates authentic TR/EN portfolio records, case studies, and starter notes.
"""

from datetime import date


def apply_seed_data(apps_or_models, only_if_empty: bool = True) -> None:
    if hasattr(apps_or_models, 'get_model'):
        SiteProfile = apps_or_models.get_model('web', 'SiteProfile')
        Project = apps_or_models.get_model('web', 'Project')
        Note = apps_or_models.get_model('web', 'Note')
        Experience = apps_or_models.get_model('web', 'Experience')
        Education = apps_or_models.get_model('web', 'Education')
        Certificate = apps_or_models.get_model('web', 'Certificate')
    else:
        SiteProfile, Project, Note, Experience, Education, Certificate = apps_or_models

    if only_if_empty and SiteProfile.objects.exists():
        return

    SiteProfile.objects.get_or_create(
        id=1,
        defaults={
            'owner_name': 'Umut Kılıçtaş',
            'role_tr': 'Bilgisayar Mühendisi',
            'role_en': 'Computer Engineer',
            'location_tr': 'Ankara, Türkiye',
            'location_en': 'Ankara, Turkey',
            'headline_tr': 'Temiz Python sistemleri, graf sinir ağları ve gömülü yazılımlar.',
            'headline_en': 'Clean Python systems, graph neural networks, and embedded firmware.',
            'lede_tr': (
                'Gazi Üniversitesi Bilgisayar Mühendisliği mezunuyum. Python veri boru hatları, '
                'PyTorch Geometric ile graf tabanlı zararlı yazılım tespiti, OpenCV ve STM32 gömülü '
                'C üzerine çalışıyorum. Karmaşıklığı saklayan süslü arayüzler yerine ölçülebilir '
                'sonuç üreten yazılımlar kurmayı tercih ediyorum.'
            ),
            'lede_en': (
                'Computer Engineering graduate from Gazi University in Ankara. I work on Python '
                'data pipelines, graph-based malware detection with PyTorch Geometric, OpenCV '
                'vision systems, and bare-metal STM32 firmware — prioritizing measurable engineering '
                'evidence over ornamental complexity.'
            ),
            'about_body_tr': (
                "## Nasıl Çalışırım\n\n"
                "Hem savunma sanayinde gömülü C (`STM32`) hem de kurumsal web/otomasyon tarafında Python "
                "deneyimi edindim. Donanım kısıtlarıyla uğraşmak bana bellek, zamanlama ve sadeliğin "
                "değerini öğretti; aynı disiplini web ve veri projelerime de taşıyorum.\n\n"
                "- **Backend & Veri:** Python, Django, FastAPI, SQLite/SQL, Pandas\n"
                "- **Yapay Zeka & Görüntü:** PyTorch Geometric (GCN, GraphSAGE, GAT, GIN), NetworkX, OpenCV\n"
                "- **Gömülü & Sistem:** C (STM32 GPIO/Timer), REST API doğrulama, Selenium otomasyonu"
            ),
            'about_body_en': (
                "## How I Work\n\n"
                "My internships spanned both bare-metal embedded C (`STM32`) in aerospace/defense and "
                "Python backend/automation tooling. Debugging hardware timers taught me to respect "
                "simplicity and explicit state — principles I carry directly into web and ML code.\n\n"
                "- **Backend & Data:** Python, Django, FastAPI, SQLite/SQL, Pandas\n"
                "- **ML & Vision:** PyTorch Geometric (GCN, GraphSAGE, GAT, GIN), NetworkX, OpenCV\n"
                "- **Embedded & Systems:** C (STM32 GPIO/Timers), REST API verification, Selenium"
            ),
            'availability_tr': 'Yeni mühendislik rollerine ve teknik iş birliklerine açık',
            'availability_en': 'Open to engineering roles and technical collaborations',
            'show_availability': True,
        },
    )

    projects_data = [
        {
            'slug': 'android-gcn-malware-detection',
            'year': '2025',
            'category': 'python-ml',
            'title_tr': 'Android Malware Detection with GNN',
            'title_en': 'Android Malware Detection with GNN',
            'tag_tr': 'Graf Sinir Ağları · Lisans Bitirme Tezi',
            'tag_en': 'Graph Neural Networks · B.Sc. Thesis',
            'summary_tr': (
                '11.035 Android APK üzerinde bipartite Uygulama ↔ İzin grafı kurarak GCN, GraphSAGE, '
                'GAT ve GIN mimarilerini kıyaslayan statik zararlı yazılım tespit sistemi.'
            ),
            'summary_en': (
                'Static Android malware detector across 11,035 APKs modeling App ↔ Permission '
                'relationships as a bipartite graph and benchmarking GCN, GraphSAGE, GAT, and GIN.'
            ),
            'body_tr': (
                "## Problem ve Yaklaşım\n\n"
                "Geleneksel statik analiz yöntemleri Android izinlerini birbirinden bağımsız birer "
                "özellik vektörü olarak görür. Oysa zararlı uygulamalar belirli izin kombinasyonlarını "
                "ortak yapısal örüntüler halinde paylaşır.\n\n"
                "Bu çalışmada AndroZoo ve Drebin veri setlerinden alınan **11.035 APK** dosyasının "
                "`AndroidManifest.xml` izinleri çıkarılarak uygulamaları ve izinleri iki ayrı düğüm "
                "tipine ayıran **bipartite graf** modeli kuruldu.\n\n"
                "## Veri Boru Hattı ve Özellik İndirgeme\n\n"
                "1. **İzin Çıkarımı:** Ham veri setinden toplam 3.503 farklı Android izni toplandı.\n"
                "2. **Varyans Filtreleme:** `VarianceThreshold` uygulanarak ayırt ediciliği düşük "
                "gürültü izinler elendi ve özellik uzayı **111 kritik izne** indirildi.\n"
                "3. **Graf İnşası:** Uygulama düğümleri ile 111 izin düğümü arasındaki kenarlar PyTorch "
                "Geometric üzerinde mesaj iletimine uygun hale getirildi.\n\n"
                "## Mimari Kıyaslama Sonuçları\n\n"
                "- **GraphSAGE:** %97,83 doğruluk (komşuluk örneklemesi sayesinde en dengeli genelleme)\n"
                "- **GIN:** %97,55 doğruluk\n"
                "- **GAT:** %97,01 doğruluk\n"
                "- **GCN:** %96,42 doğruluk\n\n"
                "Son aşamada `Androguard` ve `Streamlit` kullanılarak gerçek `.apk` dosyalarını "
                "doğrudan analiz eden bir inceleme arayüzü geliştirildi."
            ),
            'body_en': (
                "## Problem & Motivation\n\n"
                "Classical static classifiers treat Android permissions as isolated binary flags. "
                "In practice, malware families share correlated permission subgraphs.\n\n"
                "Using **11,035 APKs** combined from AndroZoo and Drebin, permissions were parsed from "
                "`AndroidManifest.xml` and modeled as a **bipartite App ↔ Permission graph**.\n\n"
                "## Pipeline & Feature Reduction\n\n"
                "1. **Extraction:** Collected 3,503 raw Android permission strings across the corpus.\n"
                "2. **Variance Filtering:** Applied `VarianceThreshold` to drop low-signal noise, "
                "compressing the feature space to **111 critical permissions**.\n"
                "3. **Graph Construction:** Built bipartite edges in PyTorch Geometric for inductive "
                "and transductive message passing.\n\n"
                "## Benchmark Results\n\n"
                "- **GraphSAGE:** 97.83% test accuracy (best generalization via neighborhood sampling)\n"
                "- **GIN:** 97.55% test accuracy\n"
                "- **GAT:** 97.01% test accuracy\n"
                "- **GCN:** 96.42% test accuracy\n\n"
                "Wrapped the trained checkpoint in an interactive `Streamlit` + `Androguard` inspector "
                "for live APK risk scoring."
            ),
            'metrics_tr': (
                "Veri Seti | 11.035 APK\n"
                "Özellik İndirgeme | 3.503 → 111 izin\n"
                "En İyi Model | GraphSAGE (%97,83)"
            ),
            'metrics_en': (
                "Dataset | 11,035 APKs\n"
                "Feature Reduction | 3,503 → 111 perms\n"
                "Best Accuracy | GraphSAGE (97.83%)"
            ),
            'technologies': 'Python, PyTorch Geometric (GCN, GraphSAGE, GAT, GIN), NetworkX, Scikit-learn, Pandas, Streamlit, Androguard',
            'diagram_type': 'gnn_bipartite',
            'github_url': 'https://github.com/umutkilictas/android-gcn-malware-detection',
            'live_url': '',
            'featured': True,
            'is_published': True,
            'display_order': 1,
        },
        {
            'slug': 'opencv-smart-presence-monitor',
            'year': '2025',
            'category': 'vision',
            'title_tr': 'OpenCV Smart Presence Monitor',
            'title_en': 'OpenCV Smart Presence Monitor',
            'tag_tr': 'Bilgisayarla Görü · Python',
            'tag_en': 'Computer Vision · Python',
            'summary_tr': (
                'Kamera akışında gerçek zamanlı yüz ve hareket varlığı algılayıp yalnızca anlamlı '
                'olayları zaman damgasıyla SQLite veritabanına işleyen hafif izleme aracı.'
            ),
            'summary_en': (
                'Lightweight camera monitor performing real-time face and motion presence detection '
                'while logging timestamped events to SQLite instead of storing idle video.'
            ),
            'body_tr': (
                "## Neden Bu Mimari?\n\n"
                "Sürekli video kaydı tutmak hem disk alanını hızla tüketir hem de sonradan incelemeyi "
                "zorlaştırır. Bunun yerine kareler yalnızca varlık doğrulandığında anlık görüntü ve "
                "yapılandırılmış zaman damgası olarak kaydedildi.\n\n"
                "## Teknik Akış\n\n"
                "- Gri tonlama dönüşümü ve gürültü azaltma ile CPU yükünün düşürülmesi\n"
                "- Haar Cascade tabanlı yüz/varlık doğrulaması\n"
                "- Soğuma süresi (cooldown) kontrolüyle ardışık tekrar kayıtların önlenmesi\n"
                "- Olayların `SQLite` tablosuna atomik olarak yazılması"
            ),
            'body_en': (
                "## Why Event Logging Over Raw Video\n\n"
                "Continuous recording burns disk space and makes auditing tedious. Instead, this pipeline "
                "evaluates incoming frames in memory and persists structured SQLite events plus snapshot "
                "captures only when presence is confirmed.\n\n"
                "## Pipeline Highlights\n\n"
                "- Grayscale conversion and smoothing to keep CPU footprint low\n"
                "- Haar Cascade face/presence verification\n"
                "- Cooldown gating to prevent duplicate burst logs\n"
                "- Timestamped event persistence in `SQLite`"
            ),
            'metrics_tr': (
                "Görüntü Motoru | OpenCV\n"
                "Kayıt Katmanı | SQLite Olay Günlüğü\n"
                "Çalışma Modu | Gerçek Zamanlı"
            ),
            'metrics_en': (
                "Vision Engine | OpenCV\n"
                "Storage | SQLite Event Log\n"
                "Mode | Real-time"
            ),
            'technologies': 'Python, OpenCV, Haar Cascade, SQLite, NumPy',
            'diagram_type': 'opencv_pipeline',
            'github_url': 'https://github.com/umutkilictas/opencv-smart-presence-monitor',
            'live_url': '',
            'featured': True,
            'is_published': True,
            'display_order': 2,
        },
        {
            'slug': 'mvc-cv-project',
            'year': '2024',
            'category': 'web-backend',
            'title_tr': 'ASP.NET MVC Katmanlı Portfolyo',
            'title_en': 'ASP.NET MVC Layered Portfolio',
            'tag_tr': 'Web & Backend · C#',
            'tag_en': 'Web & Backend · C#',
            'summary_tr': (
                'ASP.NET MVC 5, Entity Framework ve ilişkisel SQL şeması kullanılarak katmanlı '
                'mimari prensipleriyle geliştirilen dinamik içerik yönetim uygulaması.'
            ),
            'summary_en': (
                'Layered web portfolio and content management application built with ASP.NET MVC 5, '
                'Entity Framework, and a relational SQL backend.'
            ),
            'body_tr': (
                "## Mimari Özeti\n\n"
                "Veri erişim, iş mantığı ve sunum katmanlarını birbirinden ayırarak portfolyo "
                "bölümlerinin (projeler, beceriler, eğitim, deneyimler) CRUD akışlarını yöneten "
                "bir web uygulaması.\n\n"
                "- `Entity Framework` ile veritabanı şema eşleme\n"
                "- Yetkilendirilmiş yönetim paneli üzerinden içerik güncelleme\n"
                "- Temiz Model–View–Controller sorumluluk ayrımı"
            ),
            'body_en': (
                "## Architecture Overview\n\n"
                "Built to separate data access, domain logic, and Razor presentation layers while "
                "supporting full CRUD workflows across projects, skills, education, and experience.\n\n"
                "- `Entity Framework` relational mapping\n"
                "- Authenticated admin dashboard\n"
                "- Explicit Model–View–Controller separation"
            ),
            'metrics_tr': (
                "Mimari | Katmanlı MVC 5\n"
                "ORM | Entity Framework"
            ),
            'metrics_en': (
                "Architecture | Layered MVC 5\n"
                "ORM | Entity Framework"
            ),
            'technologies': 'C#, ASP.NET MVC 5, Entity Framework, SQL',
            'diagram_type': 'none',
            'github_url': 'https://github.com/umutkilictas/MVC-Cv-Project',
            'live_url': '',
            'featured': True,
            'is_published': True,
            'display_order': 3,
        },
    ]

    for proj in projects_data:
        Project.objects.update_or_create(slug=proj['slug'], defaults=proj)

    notes_data = [
        {
            'slug': 'pytorch-geometric-bipartite-graf-hatalari',
            'category': 'gnn',
            'title_tr': 'PyTorch Geometric ile Bipartite Graf Kurarken Karşılaşılan 3 Tuzak',
            'title_en': '3 Pitfalls When Building Bipartite Graphs in PyTorch Geometric',
            'summary_tr': (
                'Uygulama ve izin düğümlerinin indeks uzaylarını ayırmadan edge_index oluşturmak '
                'mesaj iletimini sessizce bozar. HeteroData ile bunu nasıl önlediğimi özetledim.'
            ),
            'summary_en': (
                'Mixing node index spaces between apps and permissions silently corrupts message '
                'passing. Here is how HeteroData keeps bipartite edges clean.'
            ),
            'body_tr': (
                "## 1. Düğüm İndeks Uzaylarının Çakışması\n\n"
                "Bipartite bir grafikte `0..N-1` aralığında hem uygulama hem izin düğümleri vardır. "
                "Tek bir homojen `Data` nesnesinde iki tarafı da `0` indeksinden başlatırsanız "
                "`edge_index` aynı düğümü kendine bağlamaya başlar.\n\n"
                "En temiz çözüm, iki düğüm tipini açıkça ayıran `HeteroData` kullanmaktır:\n\n"
                "```python\n"
                "from torch_geometric.data import HeteroData\n\n"
                "data = HeteroData()\n"
                "data['app'].x = app_features\n"
                "data['perm'].x = perm_features\n"
                "data['app', 'requests', 'perm'].edge_index = edge_index\n"
                "```\n\n"
                "## 2. Ters Kenarları (Reverse Edges) Unutmak\n\n"
                "Eğer yalnızca `app -> perm` kenarları tanımlarsanız, `perm` düğümlerinden `app` "
                "düğümlerine bilgi geri akmaz. `ToUndirected()` dönüşümüyle çift yönlü mesaj "
                "iletimi eklemeden uygulama düğümleri izin komşularından sinyal alamaz.\n\n"
                "## 3. Varyans Filtrelemeden Sonra İzole Düğümler\n\n"
                "3.503 izni 111 izne düşürdüğünüzde hiçbir filtrelenmiş izni istemeyen APK'lar "
                "derecesi 0 olan izole düğümlere dönüşebilir. Eğitim öncesi `degree == 0` kontrolü "
                "yapıp self-loop veya başlangıç özniteliği eklemek sessiz doğruluk düşüşlerini önler."
            ),
            'body_en': (
                "## 1. Colliding Node Index Spaces\n\n"
                "In a bipartite graph, both apps and permissions often start at index `0`. Passing "
                "unshifted indices into a homogeneous `Data` object silently merges distinct nodes.\n\n"
                "Using `HeteroData` separates node types explicitly:\n\n"
                "```python\n"
                "from torch_geometric.data import HeteroData\n\n"
                "data = HeteroData()\n"
                "data['app'].x = app_features\n"
                "data['perm'].x = perm_features\n"
                "data['app', 'requests', 'perm'].edge_index = edge_index\n"
                "```\n\n"
                "## 2. Missing Reverse Message Passing\n\n"
                "Defining only `app -> perm` edges starves `app` nodes during aggregation. Always "
                "add reverse edges via `T.ToUndirected()` so permission signals flow back to apps.\n\n"
                "## 3. Isolated Nodes After Feature Filtering\n\n"
                "Dropping 3,503 permissions down to 111 can leave rare benign APKs with degree zero. "
                "Auditing isolated nodes before training prevents silent accuracy drops."
            ),
            'published_at': date(2026, 11, 20),
            'is_published': True,
        },
        {
            'slug': 'django-htmx-ile-sade-mimari',
            'category': 'architecture',
            'title_tr': 'Neden Bootstrap ve SPA Yerine Django + HTMX + Özel CSS?',
            'title_en': 'Why Django + HTMX + Custom CSS Instead of Bootstrap and an SPA?',
            'summary_tr': (
                'Kişisel portfolyo ve teknik blog için neden React/Next.js veya hazır UI kitleri '
                'yerine sunucudan HTML parçaları döndüren sade bir mimari seçtiğimin kısa özeti.'
            ),
            'summary_en': (
                'Why returning small HTML fragments from Django with HTMX and hand-written CSS '
                'beats shipping an SPA or generic Bootstrap templates for a personal engineering site.'
            ),
            'body_tr': (
                "## Arayüzler Neden Birbirine Benziyor?\n\n"
                "Hazır bileşen kütüphaneleri hız kazandırır ama hemen hepsi aynı kart gölgelerini, "
                "aynı renk vurgularını ve aynı boşluk oranlarını üretir. Kendi tipografi ölçeğimizi "
                "ve CSS değişkenlerimizi yazdığımızda site gerçekten bize ait olur.\n\n"
                "## HTMX Bu Denklemde Nereye Oturur?\n\n"
                "Kategori filtreleme veya iletişim formu gibi küçük etkileşimler için ayrı bir JSON "
                "API + istemci state yönetimi kurmak gereksiz yük getirir:\n\n"
                "```html\n"
                "<a href=\"?cat=gnn\" hx-get=\"?cat=gnn\" hx-target=\"#notes-list\" hx-push-url=\"true\">\n"
                "  GNN &amp; ML\n"
                "</a>\n"
                "```\n\n"
                "> Sunucu yine tek doğruluk kaynağı olarak kalır; JavaScript çalışmasa bile düz `href` "
                "sayfayı sorunsuz açar."
            ),
            'body_en': (
                "## Why So Many Sites Look Identical\n\n"
                "Component kits speed up prototyping, yet they stamp out the same card borders, "
                "pill clouds, and spacing defaults. Writing a small set of custom CSS tokens restores "
                "intentional typography and visual restraint.\n\n"
                "## Where HTMX Fits\n\n"
                "For category filtering or submitting a contact form, building a separate JSON API "
                "and client state layer is unnecessary overhead:\n\n"
                "```html\n"
                "<a href=\"?cat=gnn\" hx-get=\"?cat=gnn\" hx-target=\"#notes-list\" hx-push-url=\"true\">\n"
                "  GNN &amp; ML\n"
                "</a>\n"
                "```\n\n"
                "> The server remains the single source of truth, and even with JavaScript disabled "
                "the plain `href` still works."
            ),
            'published_at': date(2026, 12, 1),
            'is_published': True,
        },
    ]

    for note in notes_data:
        Note.objects.update_or_create(slug=note['slug'], defaults=note)

    if not Experience.objects.exists():
        Experience.objects.create(
            role_tr='Aday Mühendis',
            role_en='Candidate Engineer',
            organization_tr='SPACEARTS UZAY HAVACILIK VE SAVUNMA SANAYİ LTD. ŞTİ.',
            organization_en='SPACEARTS AEROSPACE & DEFENSE',
            location_tr='Ankara',
            location_en='Ankara',
            period_tr='Eylül 2024 – Aralık 2024',
            period_en='Sep 2024 – Dec 2024',
            start_date=date(2024, 9, 1),
            end_date=date(2024, 12, 31),
            is_current=False,
            display_order=1,
            description_tr=(
                "STM32 mikrodenetleyici üzerinde C dili ile temel gömülü yazılım geliştirme çalışmaları gerçekleştirdim.\n"
                "GPIO kontrolü, timer kullanımı ve düşük seviyeli sürücülerle çalışma üzerine uygulamalar yaptım.\n"
                "Küçük ekranlar üzerinde grafik ve arayüz elemanlarının görüntülenmesini sağlayan bir modül geliştirdim.\n"
                "Gömülü yazılım sürecinde hata ayıklama ve donanım-yazılım etkileşimi üzerine pratik deneyim kazandım."
            ),
            description_en=(
                "Developed bare-metal embedded firmware in C on STM32 microcontrollers.\n"
                "Implemented GPIO control, hardware timers, and low-level peripheral drivers.\n"
                "Built a compact display UI module for rendering status and interface elements on small screens.\n"
                "Performed hardware-software co-debugging on target boards."
            ),
        )
        Experience.objects.create(
            role_tr='Stajyer Mühendis',
            role_en='Engineering Intern',
            organization_tr='DİVVYDRİVE BİLİŞİM TEKNOLOJİLERİ A.Ş.',
            organization_en='DİVVYDRİVE INFORMATION TECHNOLOGIES',
            location_tr='Ankara',
            location_en='Ankara',
            period_tr='Temmuz 2024 – Eylül 2024',
            period_en='Jul 2024 – Sep 2024',
            start_date=date(2024, 7, 1),
            end_date=date(2024, 9, 1),
            is_current=False,
            display_order=2,
            description_tr=(
                "Postman kullanarak REST API isteklerinin ve yanıtlarının test edilmesi üzerine çalışmalar gerçekleştirdim.\n"
                "Hazır backend servislerini entegre ederek dosya ve klasör yönetimi özelliklerine sahip bir mobil uygulama geliştirdim.\n"
                "Eğitilmiş bir yapay zekâ modeli kullanarak klasörlerde bulunan görsellerin içeriklerine göre sınıflandırılmasını sağlayan bir Python betiği yazdım.\n"
                "Selenium ile otomasyon testleri kodladım; MD5, SHA-256 ve OWASP Top 10 prensipleri üzerine çalıştım."
            ),
            description_en=(
                "Verified REST API endpoints, payloads, and edge-case responses with Postman.\n"
                "Integrated backend file/folder APIs into a mobile client application.\n"
                "Wrote a Python classification script using a trained vision model to sort images into folders by content.\n"
                "Built Selenium UI automation tests and studied MD5/SHA-256 hashing alongside OWASP Top 10."
            ),
        )

    if not Education.objects.exists():
        Education.objects.create(
            institution_tr='Gazi Üniversitesi',
            institution_en='Gazi University',
            faculty_tr='Teknoloji Fakültesi',
            faculty_en='Faculty of Technology',
            degree_tr='Lisans — Bilgisayar Mühendisliği',
            degree_en='B.Sc. — Computer Engineering',
            gpa_label_tr='GANO: 2.77 / 4.00',
            gpa_label_en='GPA: 2.77 / 4.00',
            location='Ankara',
            period='2021 – 2025',
            display_order=1,
        )
        Education.objects.create(
            institution_tr='Develi Borsa İstanbul Fen Lisesi',
            institution_en='Develi Borsa İstanbul Science High School',
            faculty_tr='',
            faculty_en='',
            degree_tr='Lise',
            degree_en='High School',
            gpa_label_tr='Mezuniyet Puanı: 87.53 / 100',
            gpa_label_en='Graduation Score: 87.53 / 100',
            location='Kayseri',
            period='2016 – 2020',
            display_order=2,
        )

    if not Certificate.objects.exists():
        certs = [
            {
                'name_tr': 'OpenCV 401',
                'name_en': 'OpenCV 401',
                'issuer': 'Turkcell Geleceği Yazanlar',
                'description_tr': 'İleri seviye bilgisayarla görü, derin öğrenme tabanlı nesne tespiti ve pratik görüntü işleme projeleri.',
                'description_en': 'Advanced computer vision, deep-learning object detection, and applied image processing.',
                'issue_date': date(2026, 8, 4),
                'certificate_no': '',
                'certificate_file': 'certificates/opencv-401.pdf',
                'display_order': 1,
            },
            {
                'name_tr': 'OpenCV 301',
                'name_en': 'OpenCV 301',
                'issuer': 'Turkcell Geleceği Yazanlar',
                'description_tr': 'Morfolojik operasyonlar, kontur analizi, kenar tespiti, filtreleme ve nesne takip algoritmaları.',
                'description_en': 'Morphological operations, contour analysis, edge detection, filtering, and object tracking.',
                'issue_date': date(2026, 8, 3),
                'certificate_no': '',
                'certificate_file': 'certificates/opencv-301.pdf',
                'display_order': 2,
            },
            {
                'name_tr': 'OpenCV 201',
                'name_en': 'OpenCV 201',
                'issuer': 'Turkcell Geleceği Yazanlar',
                'description_tr': 'Görüntü okuma, renk uzayları dönüşümü, piksel matris işlemleri ve temel görüntü işleme teknikleri.',
                'description_en': 'Color space conversions, pixel matrix operations, and core image processing techniques.',
                'issue_date': date(2026, 7, 31),
                'certificate_no': '',
                'certificate_file': 'certificates/opencv-201.pdf',
                'display_order': 3,
            },
            {
                'name_tr': 'C# Programlama',
                'name_en': 'C# Programming',
                'issuer': 'BTK Akademi',
                'description_tr': 'Nesne yönelimli programlama prensipleri, C# dili mimarisi, veri yapıları ve algoritma geliştirme.',
                'description_en': 'Object-oriented design, C# language architecture, data structures, and algorithms.',
                'issue_date': date(2025, 11, 13),
                'certificate_no': '9Xrtz4alA9',
                'certificate_file': 'certificates/csharp-programlama.pdf',
                'display_order': 4,
            },
            {
                'name_tr': 'Güvenli Yazılım Geliştirme',
                'name_en': 'Secure Software Development',
                'issuer': 'BTK Akademi',
                'description_tr': 'Web ve yazılım güvenliği, OWASP Top 10 zafiyetleri, güvenli kodlama standartları ve savunma mekanizmaları.',
                'description_en': 'Web and application security, OWASP Top 10 risks, secure coding practices, and mitigations.',
                'issue_date': date(2023, 1, 22),
                'certificate_no': 'jK1hKENyVG',
                'certificate_file': 'certificates/guvenli-yazilim-gelistirme.pdf',
                'display_order': 5,
            },
            {
                'name_tr': 'Sosyal Mühendislik ve Oltalama',
                'name_en': 'Social Engineering and Phishing',
                'issuer': 'BTK Akademi',
                'description_tr': 'Siber güvenlik farkındalığı, oltalama saldırı modelleri, bilgi güvenliği tehditleri ve korunma yöntemleri.',
                'description_en': 'Security awareness, phishing attack vectors, threat modeling, and organizational defense.',
                'issue_date': date(2023, 1, 21),
                'certificate_no': 'ax1hDVGJjX',
                'certificate_file': 'certificates/sosyal-muhendislik-ve-oltalama.pdf',
                'display_order': 6,
            },
        ]
        for cert in certs:
            Certificate.objects.create(is_published=True, **cert)
