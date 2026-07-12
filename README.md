# Sharf-SmartStore

A complete, full-stack E-Commerce web application built with **Django**, **Bootstrap 5**,
**HTML5/CSS3/JavaScript**, and **SQLite**. Built as a final-year project template covering the
full shopping lifecycle: browsing, cart, checkout, dummy payments, order tracking, reviews,
wishlists, coupons, and a staff analytics dashboard.

## Features

**Customer side:** registration/login/logout, forgot & change password, profile management,
product browsing with search/category/brand/price filters and sorting, product detail pages
with image gallery, reviews & ratings, add/update/remove cart, wishlist, checkout with coupon
codes, dummy card/wallet/COD payment, order history and tracking, contact form.

**Admin side:** full Django admin for Users, Categories, Brands, Products (+ image gallery),
Orders (+ status history), Coupons, Reviews, Banners, Contact Messages — plus a custom staff
**Analytics Dashboard** (`/dashboard/`) with sales totals, order status breakdown, top-selling
products, and low-stock/out-of-stock alerts.

## Tech Stack

- Backend: Django 5 (Python)
- Frontend: HTML5, CSS3, Bootstrap 5, vanilla JavaScript
- Database: SQLite (default, zero setup)

## Project Structure

```
online_store/
├── manage.py
├── requirements.txt
├── online_store/        # project settings, root urls
├── accounts/             # auth, profile, password management
├── store/                 # home, about, contact, banners, seed_data command
├── products/              # categories, brands, products, reviews, wishlist
├── cart/                   # session/user-based shopping cart
├── orders/                 # checkout, orders, coupons, tracking
├── payments/               # dummy payment gateway simulation
├── dashboard/               # staff analytics dashboard
├── templates/                # all HTML templates
├── static/                    # css/js/images
└── media/                      # uploaded product/category/user images
```

## Setup Instructions

1. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Create the database and tables**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Load sample data** (creates a superuser `admin` / `Admin@12345`, sample categories,
   brands, products, and a `WELCOME10` coupon)
   ```bash
   python manage.py seed_data
   ```
   Or create your own superuser instead:
   ```bash
   python manage.py createsuperuser
   ```

5. **Run the development server**
   ```bash
   python manage.py runserver
   ```

6. Visit:
   - Storefront: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/
   - Staff dashboard: http://127.0.0.1:8000/dashboard/ (staff login required)

## Notes

- Password-reset emails are printed to the console (`EMAIL_BACKEND` = console backend) —
  check your terminal for the reset link when testing "Forgot Password".
- Payments are simulated (`payments` app) — no real payment gateway or transactions are involved.
- `DEBUG = True` and `SECRET_KEY` are set for local development. Change both before deploying
  to production, and set `ALLOWED_HOSTS` appropriately.
- Run the test suite with:
  ```bash
  python manage.py test
  ```
