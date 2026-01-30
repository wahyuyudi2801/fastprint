# 🛒 Product Management System

Aplikasi **Product Management System** berbasis **Django REST Framework** sebagai Backend dan **Vue 3 + Vuetify** sebagai Frontend.  
Digunakan untuk mengelola data **Product, Category, dan Status** dengan fitur CRUD, filtering, dan dashboard ringkasan data.

---

## 📌 Tech Stack

### Backend
- Python 3.x
- Django
- Django REST Framework (DRF)
- MySQL
- CORS Headers

### Frontend
- Vue 3 (Composition API)
- Vuetify 3
- Vue Router
- Axios


---

## 🚀 Features

### ✅ Product
- Create, Read, Update, Delete (CRUD)
- Relasi ke Category dan Status
- Filter product berdasarkan status
- Harga otomatis ditampilkan dalam format Rupiah

### ✅ Category
- CRUD Category
- Digunakan sebagai relasi Product

### ✅ Status
- CRUD Status
- Ditampilkan sebagai badge di tabel

### ✅ Dashboard
- Total jumlah Product
- Total jumlah Category

---

## 🔗 API Endpoints
    path('category', category_list),
    path('category/<int:id>', category_detail),
    path('product', product_list),
    path('product/<int:id>', product_detail),
    path('status', status_list),
    path('fastprint', fastprint),
### Product
| Method | Endpoint | Description |
|------|---------|-------------|
| GET | `/product` | List product |
| GET | `/product?status=1` | Filter by status |
| POST | `/product` | Create product |
| PUT | `/product/{id}` | Update product |
| DELETE | `/product/{id}` | Delete product |

### Category
| Method | Endpoint | Description |
|------|----------|-------------|
| GET | `/category` | List category |
| POST | `/category` | Create category |
| PUT | `/category/{id}` | Update category |
| DELETE | `/category/{id}` | Delete category |

### Status
| Method | Endpoint | Description |
|------|----------|-------------|
| GET | `/status` | List status |

### Fastprint API
| Method | Endpoint | Description |
|------|----------|-------------|
| GET | `/fastprint` | Handle Fastprint API |

---

## 🖥️ Frontend Screenshots

### Dashboard

![Dashboard](./images/dashboard.png)

### Category List

![Category List](./images/category.png)

### Create Category

![Create Category](./images/create-category.png)

### Edit Category

![Edit Category](./images/edit-category.png)

### Product List

![Product List](./images/product.png)

### Create Product

![Create Product](./images/create-product.png)

### Edit Product

![Edit Product](./images/edit-product.png)

## 📦 Installation

### Backend
- Clone the repository
```bash
git clone <repo_url>
cd <project_name>
```
- Create a Virtual Environment
```bash
python -m venv env
```
- Windows:
```bash
.\myenv\Scripts\activate
```
- Linux/Mac:
```bash
source env/bin/activate
```
- Install requirements

```bash
pip install -r django djangorestframework mysqlclient corsheaders
```
- Make and run migration
```bash
python manage.py makemigrations
python manage.py migrate
```
- Run server
```bash
python manage.py runserver
```

### Frontend
- Change to frontend directory
```bash
cd frontend
```
- Copy file ".env.example" to ".env"
```bash
cp .env.example .env
```
- Install dependencies
```bash
npm install
npm run dev
```