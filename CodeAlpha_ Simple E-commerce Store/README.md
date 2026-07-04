# 🛒 E-Shop - Django E-Commerce Platform

A fully functional e-commerce website with product management, shopping cart, user authentication, and order processing.

## ✨ Features

- Product browsing with search & categories
- Shopping cart with real-time stock management
- User registration, login & logout
- Order processing with confirmation
- Order history tracking
- Admin panel for product & order management

## 🚀 Tech Stack

- **Backend**: Django 6.0.6
- **Database**: SQLite3
- **Frontend**: HTML, CSS, JavaScript
- **Image Processing**: Pillow

## 📁 Project Structure
commerceProject/
├── ecommerce/ # Project settings
├── store/ # Main application
│ ├── templates/ # HTML templates
│ └── models.py # Database models
├── media/ # Product images
├── db.sqlite3 # Database
└── manage.py # Django management

## 🔧 Quick Setup

### 1. Enter Project
```bash
git clone <your-repo-url>
cd EcommerceProject


# 2. Setup virtual environment
python -m venv env
env\Scripts\activate  # Windows
# source env/bin/activate  # Mac/Linux

# 3. Install dependencies
pip install django pillow

# 4. Setup database
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser

# 5. Run server
python manage.py runserver


Usage Guide
For Users
1. Browse Products
Visit the homepage to see all available products

Use the search bar to find specific products

Click on categories to filter products

2. Add to Cart
Click "Add to Cart" on any product

Stock quantity decreases automatically

View cart count in the navigation bar

3. Manage Cart
Click "Cart" in navigation to view items

Update quantities or remove items

Stock updates in real-time

4. Place Order
Click "Proceed to Checkout"

Fill in shipping address and phone number

Confirm order and receive confirmation

5. Track Orders
Login to your account

Click "My Orders" to view order history

See order status (Pending, Processing, Completed, Cancelled)

For Admins
1. Access Admin Panel
Go to http://127.0.0.1:8000/admin/

Login with superuser credentials

2. Add Products
Click "Products" → "Add Product"

Fill in product details

Upload product image

Set price and stock quantity

3. Manage Categories
Click "Categories" → "Add Category"

Enter category name (slug auto-generates)

Categories help organize products

4. Process Orders
Click "Orders" to see all orders

Update order status as needed

View order details and items.


Access
Site: http://127.0.0.1:8000/

Admin: http://127.0.0.1:8000/admin/


Features
✅ Product browsing with search & categories

✅ Shopping cart with stock management

✅ User registration & login

✅ Order processing & history

✅ Admin panel for products & orders


Tech
Django 6.0.6

SQLite3

HTML, CSS, JavaScript

Pillow (image processing)

Commands
python manage.py runserver         
python manage.py makemigrations     
python manage.py migrate           
python manage.py createsuperuser    




Author
Your HARINI.V

GitHub: https://github.com/hariniv006

Email: harini.vgolden2006@gmail.com