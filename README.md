# 🍽️ FreshBit Restaurant Management System

A complete web-based restaurant management system built with Flask and MySQL. Allows customers to order food online, make payments, and book tables. Admins can manage menu, orders, reservations, and view analytics.

## ✨ Features

### Customer Features
- 👤 User registration and login
- 🍔 Browse restaurant menu
- 🛒 Shopping cart management
- 💳 Online payment (4 payment methods)
- 📦 Order tracking
- 📅 Table reservations with double booking prevention
- 💰 Transaction history
- ⏰ Available time slots for reservations

### Admin Features
- 📊 Admin dashboard
- 🍽️ Menu management (Add, Edit, Delete)
- 🪑 Table management
- 📋 Order management with status tracking
- 📅 Reservation management
- 💳 Transaction management
- 📈 Analytics and financial reports
- 👥 User management

## 🛠️ Tech Stack

- **Backend:** Flask 2.3.3 (Python)
- **Frontend:** HTML5, CSS3, JavaScript, Bootstrap 5
- **Database:** MySQL
- **Database Driver:** PyMySQL 1.1.0
- **Icons:** Font Awesome 6

## 📁 Project Structure

```
restaurant_app/
├── app.py                          # Main Flask application
├── models.py                       # Database functions
├── config.py                       # Configuration
├── requirements.txt                # Python dependencies
├── .gitignore                      # Git ignore rules
├── README.md                       # This file
├── TECH_STACK.md                   # Technology stack details
├── PROJECT_OVERVIEW.md             # Project overview
├── create_transactions_table.sql   # Database schema
├── templates/                      # HTML templates
│   ├── base.html                   # Base template
│   ├── index.html                  # Homepage
│   ├── login.html                  # Login page
│   ├── register.html               # Registration page
│   ├── menu.html                   # Menu page
│   ├── cart.html                   # Shopping cart
│   ├── payment.html                # Payment page
│   ├── orders.html                 # Orders page
│   ├── booking.html                # Table booking
│   ├── transactions.html           # Transaction history
│   ├── admin.html                  # Admin dashboard
│   ├── analytics.html              # Analytics dashboard
│   └── admin_transactions.html     # Admin transactions
└── static/                         # Static files
    ├── style.css                   # Styling
    └── script.js                   # JavaScript
```

## 🔐 Security Features

✅ User authentication and session management
✅ Input validation and sanitization
✅ SQL injection prevention (parameterized queries)
✅ User isolation (users see only their data)
✅ Admin access control
✅ ACID database transactions
✅ Password validation
✅ Email format validation

## 📊 Database Schema

### 7 Tables
- **users** - Customer and admin accounts
- **menu_items** - Restaurant menu
- **tables** - Restaurant tables
- **orders** - Customer orders
- **order_items** - Items in each order
- **reservations** - Table bookings
- **transactions** - Payment records

## 🔄 Order Status Flow

```
P (Pending) → PR (Preparing) → R (Ready) → C (Completed)
```

## 📈 Analytics Dashboard

Admins can view:
- Total revenue
- Order statistics
- Customer count
- Top menu items
- Payment method breakdown
- Order status distribution

## 🎯 Key Features

### Double Booking Prevention
- System prevents booking the same table at the same time
- Shows available time slots dynamically

### Transaction Tracking
- Complete payment audit trail
- Payment method recording
- Transaction status tracking

### Financial Reporting
- Revenue tracking
- Payment method analysis
- Business metrics


**Version:** 1.0
**Last Updated:** April 29, 2026
**Status:** Complete and Production Ready
