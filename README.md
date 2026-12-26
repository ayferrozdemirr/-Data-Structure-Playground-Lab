# Data Structure Playground Lab

## Projenin Amacı

Bu projenin amacı, Python programlama dili kullanarak temel veri yapılarının çalışma mantığını öğrenmek ve bu yapıları sınıflar yardımıyla oluşturmaktır.

Proje kapsamında Stack, Queue, Linked List ve HashMap veri yapıları geliştirilmiştir. Her veri yapısında ekleme, silme ve arama işlemleri uygulanmıştır.

## Dosya Yapısı

```text
13-data-structure-playground/
│
├── stack.py
├── queue.py
├── linked_list.py
├── hashmap.py
└── README.md
```

## Kullanılan Veri Yapıları

### 1. Stack (Yığın)

Stack, LIFO (Last In, First Out) mantığıyla çalışır. Son eklenen eleman ilk olarak çıkarılır.

Kullanılan metotlar:

- `push()`: Eleman ekleme
- `pop()`: Eleman çıkarma
- `peek()`: En üstteki elemanı görüntüleme
- `search()`: Eleman arama

Kullanım alanları:

- Geri alma işlemleri
- Tarayıcı geçmişi
- Fonksiyon çağrıları

### 2. Queue (Kuyruk)

Queue, FIFO (First In, First Out) mantığıyla çalışır. İlk eklenen eleman ilk olarak çıkarılır.

Kullanılan metotlar:

- `enqueue()`: Kuyruğa eleman ekleme
- `dequeue()`: Kuyruktan eleman çıkarma
- `peek()`: İlk elemanı görüntüleme
- `search()`: Eleman arama

Kullanım alanları:

- Müşteri sıraları
- Yazıcı kuyrukları
- İşlem sıralama sistemleri

### 3. Linked List (Bağlı Liste)

Linked List, birbirine bağlı düğümlerden oluşan bir veri yapısıdır. Her düğüm kendi değerini ve bir sonraki düğümün bağlantısını tutar.

Kullanılan metotlar:

- `insert()`: Yeni düğüm ekleme
- `delete()`: Düğüm silme
- `search()`: Eleman arama

Kullanım alanları:

- Müzik çalma listeleri
- Dinamik veri yönetimi
- Sık değişen veri listeleri

### 4. HashMap (Hash Tablosu)

HashMap, verileri anahtar ve değer çiftleri şeklinde saklayan bir veri yapısıdır. Anahtarların hangi konumda saklanacağı bir hash fonksiyonu ile belirlenir.

Bu projede hash çakışmaları ayrı zincirleme yöntemiyle çözülmüştür. HashMap sabit kova sayısına sahiptir.

Kullanılan metotlar:

- `put()`: Veri ekleme ve güncelleme
- `get()`: Veriye ulaşma
- `delete()`: Veri silme
- `search()`: Anahtar arama

Kullanım alanları:

- Kullanıcı kayıtları
- Telefon rehberleri
- Öğrenci not sistemleri

## Hangi Veri Yapısı Ne Zaman Kullanılır?

| Veri Yapısı | Çalışma Mantığı | Kullanım Amacı |
|---|---|---|
| Array | İndeks tabanlı erişim | Sıralı verileri saklama |
| Stack | LIFO | Geri alma işlemleri |
| Queue | FIFO | Sıralı işlemleri yönetme |
| Linked List | Bağlantılı düğümler | Dinamik veri yönetimi |
| HashMap | Anahtar-değer ilişkisi | Anahtar üzerinden veri arama |

## Kullanılan Teknolojiler

- Python 3
- Nesne yönelimli programlama (OOP)
- Class ve Object yapıları
- Algoritmik düşünme
- Temel veri yapıları

## Sonuç

Bu lab çalışmasında temel veri yapılarının çalışma mantığı, avantajları ve kullanım alanları incelenmiştir. Her veri yapısının farklı ihtiyaçlara yönelik çözümler sunduğu görülmüştür. Python sınıfları kullanılarak veri yapıları oluşturulmuş ve temel işlemler başarıyla uygulanmıştır.
