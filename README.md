# 📚 DRF Library API

## 🔹 Loyihaning maqsadi

Bu loyiha **Django Rest Framework (DRF)** va **JWT autentifikatsiya** yordamida kitoblarni boshqarish API yaratadi.
Foydalanuvchilar:

* Ro‘yxatdan o‘tadi va login qiladi (JWT token bilan)
* Kitob qo‘shadi, tahrirlaydi va o‘chiradi (faqat o‘z kitoblari)
* Hamma foydalanuvchilar kitoblarni ko‘rishi mumkin

Loyiha junior dasturchilar uchun **DRF, JWT, permissions va CRUD**ni o‘rganish uchun mo‘ljallangan.

---

## 🔹 Texnologiyalar

* Python 3.13
* Django 5.2
* Django Rest Framework 3.16
* djangorestframework-simplejwt 5.5
* SQLite (boshlang‘ich DB uchun)

---

## 🔹 Loyihaning struktura

```
drf-library-api/
│
├── core/        # Django project settings
│   ├── settings.py
│   └── urls.py
│
├── books/                      # Kitoblar app
│   ├── models.py               # Book modeli
│   ├── serializers.py          # DRF serializer
│   ├── views.py                # API views (ViewSets)
│   ├── urls.py                 # API endpoints
│   └── admin.py                # Admin panel konfiguratsiyasi
│
├── accounts/                   # User auth app
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── manage.py
└── requirements.txt
```

---

## 🔹 O‘rnatish (Installation)

1. Virtual environment yaratish va aktivlashtirish:

```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

2. Paketlarni o‘rnatish:

```bash
pip install -r requirements.txt
```

3. Migrations yaratish va DB update:

```bash
python manage.py makemigrations
python manage.py migrate
```

4. Superuser yaratish (admin panel uchun):

```bash
python manage.py createsuperuser
```

5. Serverni ishga tushirish:

```bash
python manage.py runserver
```

---

## 🔹 API Endpoints

| Endpoint                   | Method    | Tavsif                             |
| -------------------------- | --------- | ---------------------------------- |
| `/api/books/`              | GET       | Barcha kitoblar ro‘yxati           |
| `/api/books/`              | POST      | Yangi kitob yaratish (login talab) |
| `/api/books/{id}/`         | GET       | Kitob tafsiloti                    |
| `/api/books/{id}/`         | PUT/PATCH | Kitobni tahrirlash (faqat owner)   |
| `/api/books/{id}/`         | DELETE    | Kitobni o‘chirish (faqat owner)    |
| `/api/auth/login/`         | POST      | JWT token olish                    |
| `/api/auth/token/refresh/` | POST      | JWT token yangilash                |

---

## 🔹 Kitob modeli (Book Model)

```python
class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    description = models.TextField()
    published_date = models.DateField()
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="books")
    created_at = models.DateTimeField(auto_now_add=True)
```

* `owner` – kitob egasini ko‘rsatadi
* `created_at` – qo‘shilgan sana

---

## 🔹 Admin panel

* Admin panel: `http://127.0.0.1:8000/admin/`
* Kitoblarni qo‘shish, tahrirlash va o‘chirish mumkin
* `list_display`, `list_filter` va `search_fields` bilan qulay boshqaruv

---

## 🔹 JWT Autentifikatsiya

* Login qilish: `/api/auth/login/`
* Natija: `access` va `refresh` token
* Token yordamida API-ga kirish:

```
Authorization: Bearer <access_token>
```

---

## 🔹 Keyingi kengaytirish imkoniyatlari

* Kitob kategoriyalari (Category modeli)
* Kitoblarga sharh qo‘shish (Review modeli)
* Foydalanuvchi “favorites” funksiyasi
* Pagination va filtering (title / author)

---

## 🔹 Test qilish

1. JWT token olish
2. API endpointlarni Postman yoki curl yordamida test qilish
3. Admin panel orqali Book modelini boshqarish
