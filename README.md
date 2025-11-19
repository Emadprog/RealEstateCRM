# 🏠 RealEstateCRM
نظام CRM عقاري بسيط مبني باستخدام **Django** يساعد شركات ووسطاء العقارات على إدارة العقارات والعملاء بطريقة منظمة وسهلة.

---

## 📌 مميزات المشروع
- إضافة وتعديل وحذف العقارات.
- تصنيف العقارات حسب النوع (شقق – فيلات – محلات – أراضي).
- إدارة بيانات العملاء المهتمين بالعقارات.
- نظام تسجيل دخول للمسؤول.
- واجهة بسيطة وسريعة مبنية داخل Django Admin.
- قاعدة بيانات SQLite جاهزة للتجربة.

---

## 🧱 التقنيات المستخدمة
- **Python 3**
- **Django**
- **SQLite**
- **HTML / CSS** (إن وجدت صفحات)
- Git & GitHub

---ealEstateCRM/
│── realestate_crm/
│ ├── settings.py
│ ├── urls.py
│ ├── wsgi.py
│── properties/
│ ├── models.py
│ ├── views.py
│ ├── admin.py
│── db.sqlite3
│── manage.py

---

## 🚀 تشغيل المشروع محليًا
### 1️⃣ تثبيت المتطلبات
```bash
pip install -r requirements.txt
python manage.py runserver
http://127.0.0.1:8000/admin


## 📂 هيكل المشروع (Structure)
