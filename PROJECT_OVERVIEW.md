# 🍽️ FreshBit Restaurant Management System - Project Overview

## What is FreshBit?

FreshBit is a **complete web-based restaurant management system** that allows customers to order food online and admins to manage the restaurant operations efficiently.

---

## 🎯 Project Purpose

To provide a modern, user-friendly platform for:
- **Customers:** Browse menu, place orders, make payments, book tables
- **Admins:** Manage menu, orders, tables, reservations, and view analytics

---

## 📋 Key Features

### For Customers
1. **User Account**
   - Register and login
   - View profile
   - Order history

2. **Shopping**
   - Browse menu items
   - Add items to cart
   - Remove items from cart
   - View cart summary

3. **Ordering**
   - Place orders
   - Select payment method (Card, Cash, Wallet, Bank)
   - Track order status
   - View transaction history

4. **Table Reservation**
   - Book restaurant tables
   - Select date and time
   - Prevent double bookings
   - View available time slots

### For Admins
1. **Dashboard**
   - Overview of all operations
   - Quick access to all features

2. **Menu Management**
   - Add new menu items
   - Edit existing items
   - Delete items
   - Set prices and availability

3. **Table Management**
   - Add tables
   - Edit table capacity
   - Delete tables
   - Track table status

4. **Order Management**
   - View all orders
   - Update order status (Pending → Preparing → Ready → Completed)
   - View order details and items

5. **Reservation Management**
   - View all reservations
   - Confirm or cancel reservations
   - Track reservation status

6. **Transaction Management**
   - View all customer payments
   - Track payment methods
   - Monitor transaction status
   - View financial summary

7. **Analytics & Reports**
   - Total revenue
   - Order statistics
   - Customer count
   - Top menu items
   - Payment method breakdown
   - Order status distribution

---

## 🏗️ System Architecture

### Three-Tier Architecture

```
┌─────────────────────────────────────────┐
│         PRESENTATION LAYER              │
│  (HTML, CSS, JavaScript, Bootstrap)     │
│  - User Interface                       │
│  - Forms and Navigation                 │
└─────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────┐
│         APPLICATION LAYER               │
│  (Flask, Python)                        │
│  - Business Logic                       │
│  - Route Handling                       │
│  - Session Management                   │
│  - Payment Processing                   │
└─────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────┐
│         DATA LAYER                      │
│  (MySQL, PyMySQL)                       │
│  - Database Operations                  │
│  - Data Persistence                     │
│  - Transactions                         │
└─────────────────────────────────────────┘
```

---

## 💾 Database Structure

### 7 Tables

1. **users** - Customer and admin accounts
2. **menu_items** - Restaurant menu
3. **tables** - Restaurant tables
4. **orders** - Customer orders
5. **order_items** - Items in each order
6. **reservations** - Table bookings
7. **transactions** - Payment records

### Relationships
```
users (1) ──→ (N) orders
users (1) ──→ (N) reservations
users (1) ──→ (N) transactions

orders (1) ──→ (N) order_items
orders (1) ──→ (1) transactions

menu_items (1) ──→ (N) order_items

tables (1) ──→ (N) reservations
```

---

## 🔄 User Journey

### Customer Journey

```
1. REGISTRATION/LOGIN
   ↓
2. BROWSE MENU
   ↓
3. ADD ITEMS TO CART
   ↓
4. PLACE ORDER
   ↓
5. PAYMENT PAGE
   ↓
6. SELECT PAYMENT METHOD
   ↓
7. COMPLETE PAYMENT
   ↓
8. ORDER CONFIRMATION
   ↓
9. TRACK ORDER STATUS
   ↓
10. VIEW TRANSACTION HISTORY
```

### Table Reservation Journey

```
1. LOGIN
   ↓
2. GO TO BOOKING PAGE
   ↓
3. SELECT TABLE
   ↓
4. SELECT DATE
   ↓
5. SELECT TIME (from available slots)
   ↓
6. CONFIRM RESERVATION
   ↓
7. RESERVATION CONFIRMED
```

---

## 🔐 Security Features

✅ **Authentication**
- User login/logout
- Session management
- Admin role verification

✅ **Validation**
- Email format validation
- Password strength validation
- Input sanitization
- Cart validation
- Date validation

✅ **Database Security**
- Parameterized queries (prevent SQL injection)
- Foreign key constraints
- ACID transactions
- Data integrity

✅ **Access Control**
- User isolation (users see only their data)
- Admin-only routes
- Role-based access

---

## 📊 Order Status Flow

```
P (Pending)
    ↓
PR (Preparing)
    ↓
R (Ready)
    ↓
C (Completed)
```

---

## 💳 Payment Methods

1. **💳 Credit/Debit Card**
2. **💵 Cash on Delivery**
3. **📱 Digital Wallet**
4. **🏦 Bank Transfer**

---

## 📈 Analytics Dashboard

Admins can view:
- **Total Revenue** - Sum of all completed payments
- **Total Orders** - Count of all orders
- **Total Customers** - Count of registered users
- **Total Reservations** - Count of all bookings
- **Average Order Value** - Revenue ÷ Orders
- **Top Menu Items** - Most ordered items
- **Order Status Distribution** - Pending, Preparing, Ready, Completed
- **Payment Method Breakdown** - Revenue by payment method

---

## 🛠️ Technology Stack

| Layer | Technology |
|-------|-----------|
| **Backend** | Flask (Python) |
| **Frontend** | HTML5, CSS3, JavaScript |
| **Database** | MySQL |
| **UI Framework** | Bootstrap 5 |
| **Icons** | Font Awesome 6 |
| **Database Driver** | PyMySQL |

---

## 📱 Responsive Design

- ✅ Desktop (1920px+)
- ✅ Tablet (768px - 1024px)
- ✅ Mobile (320px - 767px)
- ✅ All modern browsers supported

---

## 🚀 Key Workflows

### Order Placement Workflow

```
1. Customer adds items to cart
2. Customer clicks "Place Order"
3. Order created in database
4. Transaction record created (status='pending')
5. Customer redirected to payment page
6. Customer selects payment method
7. Payment processed
8. Transaction status updated to 'completed'
9. Order status updated to 'PR' (Preparing)
10. Customer sees success message
11. Order appears in customer's order history
```

### Double Booking Prevention

```
1. Customer selects table
2. Customer selects date
3. System checks if table is available for that date/time
4. If available: Show available time slots
5. If booked: Show error message
6. Customer selects available time slot
7. Reservation confirmed
```

### Admin Order Management

```
1. Admin views all orders
2. Admin sees order details (items, total, customer)
3. Admin updates order status
4. Customer sees status update in real-time
5. Admin can view order items
6. Admin can track order progress
```

---

## 📊 System Statistics

| Metric | Count |
|--------|-------|
| Database Tables | 7 |
| Database Functions | 40+ |
| Flask Routes | 30+ |
| HTML Templates | 13 |
| Features | 20+ |
| Payment Methods | 4 |
| Order Statuses | 4 |
| User Roles | 2 (Customer, Admin) |

---

## ✨ Unique Features

1. **Double Booking Prevention** - Prevents overbooking of tables
2. **Available Time Slots** - Shows real-time available reservation times
3. **Transaction Tracking** - Complete payment audit trail
4. **Financial Analytics** - Revenue tracking and reporting
5. **Multi-Payment Methods** - Flexible payment options
6. **Admin Dashboard** - Comprehensive management interface
7. **Order Status Tracking** - Real-time order updates
8. **User Isolation** - Secure data separation

---

## 🎯 Business Benefits

✅ **For Restaurant Owners:**
- Increase online orders
- Reduce manual work
- Track revenue
- Manage inventory
- Improve customer service
- Data-driven decisions

✅ **For Customers:**
- Easy online ordering
- Multiple payment options
- Table reservations
- Order tracking
- Transaction history
- Better user experience

---

## 🔄 Data Flow Example

### Order Placement

```
Customer adds Burger (₹8.99 × 2) + Fries (₹3.99 × 1)
Total: ₹21.97
    ↓
Customer clicks "Place Order"
    ↓
Backend calculates total
    ↓
INSERT INTO orders (user_id=5, total_price=21.97, status='P')
INSERT INTO order_items (order_id=42, item_id=1, quantity=2)
INSERT INTO order_items (order_id=42, item_id=3, quantity=1)
INSERT INTO transactions (order_id=42, user_id=5, amount=21.97, status='pending')
    ↓
Customer redirected to payment page
    ↓
Customer selects "Card"
    ↓
UPDATE transactions SET status='completed', payment_method='card'
UPDATE orders SET status='PR'
    ↓
Customer sees "Payment successful!"
    ↓
Order appears in customer's order history
```

---

## 🌐 Deployment Ready

✅ Clean code structure
✅ No hardcoded credentials
✅ Environment-based configuration
✅ Database schema provided
✅ Requirements.txt included
✅ .gitignore configured
✅ Production-ready

---

## 📝 Project Status

**Status:** ✅ **COMPLETE AND PRODUCTION READY**

- All features implemented
- All bugs fixed
- All tests passing
- Ready for deployment
- Ready for GitHub

---

## 🚀 Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure database:**
   - Update `config.py` with MySQL credentials
   - Run `create_transactions_table.sql`

3. **Run application:**
   ```bash
   python app.py
   ```

4. **Access application:**
   - Open browser: `http://localhost:5000`
   - Register as customer or login as admin

---

## 📞 Support

For questions about the project:
- Check `TECH_STACK.md` for technical details
- Review code comments in `app.py` and `models.py`
- Check database schema in `create_transactions_table.sql`

---

**Project Version:** 1.0
**Last Updated:** April 29, 2026
**Status:** Production Ready ✅
