# Inventory Management System

Python ile geliştirilmiş, terminal tabanlı bir stok yönetim sistemidir.  
Uygulama; ürün ekleme, listeleme, arama, güncelleme, silme ve kritik stok kontrolü işlemlerini destekler.

## Özellikler

- Ürün ekleme
- Ürünleri listeleme
- Ürün adına veya kategoriye göre arama
- Ürün bilgilerini güncelleme
- Ürün silme
- Kritik stok seviyesindeki ürünleri görüntüleme
- Otomatik ürün ID oluşturma
- JSON ile kalıcı veri saklama
- Hatalı kullanıcı girişlerini kontrol etme
- Birim kâr hesaplama

## Kullanılan Teknolojiler

- Python
- JSON
- Nesne Yönelimli Programlama
- Dosya işlemleri
- Hata yönetimi

## Proje Yapısı

```text
InventoryManagementSystem/
├── data/
│   └── products.json
├── models/
│   └── product.py
├── main.py
├── README.md
└── .gitignore