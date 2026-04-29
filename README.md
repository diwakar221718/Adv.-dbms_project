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

## 📋 Prerequisites

- Python 3.11+
- MySQL Server
- pip (Python package manager)

## 🚀 Installation

### 1. Clone the repository
```bash
git clone https://github.com/diwakar221718/Adv.-dbms_project.git
cd Adv.-dbms_project
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure database
- Update `config.py` with your MySQL credentials:
```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'your_mysql_user',
    'password': 'your_mysql_password',
    'database': 'restaurant_db'
}
```

### 5. Create database and tables
```bash
# Create database
mysql -u your_user -p -e "CREATE DATABASE restaurant_db;"

# Import schema
mysql -u your_user -p restaurant_db < create_transactions_table.sql
```

### 6. Run the application
```bash
python app.py
```

### 7. Access the application
Open your browser and go to: `http://localhost:5000`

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

## 💳 Payment Methods

1. **Credit/Debit Card** 💳
2. **Cash on Delivery** 💵
3. **Digital Wallet** 📱
4. **Bank Transfer** 🏦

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

## 🧪 Testing

### Test Accounts

**Admin Account:**
- Email: admin@restaurant.com
- Password: admin123

**Customer Account:**
- Email: customer@restaurant.com
- Password: customer123

## 📱 Responsive Design

- ✅ Desktop (1920px+)
- ✅ Tablet (768px - 1024px)
- ✅ Mobile (320px - 767px)
- ✅ All modern browsers supported

## 🚀 Deployment

### For Production

1. **Install production WSGI server:**
```bash
pip install gunicorn
```

2. **Run with Gunicorn:**
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

3. **Configure web server (Nginx/Apache)**

4. **Set up SSL certificate**

5. **Configure environment variables**

### Recommended Hosting
- AWS (EC2 + RDS)
- Google Cloud Platform
- Azure
- DigitalOcean
- Heroku
- Linode

## 📚 Documentation

- **TECH_STACK.md** - Detailed technology stack information
- **PROJECT_OVERVIEW.md** - Complete project overview
- **Code comments** - Inline documentation in app.py and models.py

## 🐛 Known Issues

None currently. System is production-ready.

## 📝 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

Diwakar Yadav

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Support

For support, email: diwakar221718@gmail.com

## ✅ Status

**Production Ready:** Yes ✅

All features implemented, tested, and ready for deployment.

---

**Version:** 1.0
**Last Updated:** April 29, 2026
**Status:** Complete and Production Ready
