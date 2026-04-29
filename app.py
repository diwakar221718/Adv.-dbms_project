
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import models
from config import SECRET_KEY
from models import (
    validate_email, 
    validate_price, 
    validate_capacity, 
    validate_reservation_date,
    validate_cart_items,
    check_booking_conflict,
    update_table,
    delete_table
)
import re

app = Flask(__name__)
app.secret_key = SECRET_KEY

# ===== VALIDATION FUNCTIONS (App-specific) =====
def validate_password(password):
    """Validate password strength"""
    if len(password) < 6:
        return False, "Password must be at least 6 characters"
    if len(password) > 50:
        return False, "Password must be less than 50 characters"
    return True, ""

def validate_name(name):
    """Validate user name"""
    if len(name) < 2:
        return False, "Name must be at least 2 characters"
    if len(name) > 50:
        return False, "Name must be less than 50 characters"
    if not re.match(r'^[a-zA-Z\s]+$', name):
        return False, "Name can only contain letters and spaces"
    return True, ""

# Context processor to make cart_count available in all templates
@app.context_processor
def inject_cart_count():
    cart = session.get('cart', [])
    cart_count = len(cart) if cart else 0  # Count unique items, not total quantity
    return {'cart_count': cart_count}

# ----------------- helpers -----------------
def login_required(fn):
    from functools import wraps
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login first')
            return redirect(url_for('login'))
        return fn(*args, **kwargs)
    return wrapper

def admin_only(fn):
    from functools import wraps
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not session.get('is_admin'):
            flash('Access denied: admins only')
            return redirect(url_for('index'))
        return fn(*args, **kwargs)
    return wrapper

# ----------------- public routes -----------------
@app.route('/')
def index():
    menu_items = models.get_menu_items()
    cart = session.get('cart', [])
    cart_count = sum(item['quantity'] for item in cart)
    return render_template('index.html', menu_items=menu_items, cart_count=cart_count)

# register (plain password)
@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        
        # Validate name
        is_valid, error_msg = validate_name(name)
        if not is_valid:
            flash(f'Invalid name: {error_msg}', 'danger')
            return redirect(url_for('register'))
        
        # Validate email format
        if not validate_email(email):
            flash('Invalid email format', 'danger')
            return redirect(url_for('register'))
        
        # Check if email already exists
        if models.get_user_by_email(email):
            flash('Email already registered', 'danger')
            return redirect(url_for('register'))
        
        # Validate password
        is_valid, error_msg = validate_password(password)
        if not is_valid:
            flash(f'Invalid password: {error_msg}', 'danger')
            return redirect(url_for('register'))
        
        # Check password confirmation
        if password != confirm_password:
            flash('Passwords do not match', 'danger')
            return redirect(url_for('register'))
        
        # All validations passed - create user
        models.add_user(name, email, password, is_admin=0)
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

# login (plain password)
@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        
        # Validate email format
        if not validate_email(email):
            flash('Invalid email format', 'danger')
            return render_template('login.html')
        
        # Validate password not empty
        if not password:
            flash('Password is required', 'danger')
            return render_template('login.html')
        
        # Get user from database
        user = models.get_user_by_email(email)
        
        # Check credentials
        if user and user['password'] == password:
            session['user_id'] = user['id']
            session['user_name'] = user['name']
            session['is_admin'] = bool(user.get('is_admin', 0))
            flash('Logged in successfully', 'success')
            # Redirect admin to admin dashboard, regular users to home
            if session['is_admin']:
                return redirect(url_for('admin_dashboard'))
            return redirect(url_for('index'))
        
        flash('Invalid email or password', 'danger')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out')
    return redirect(url_for('index'))

# menu: browse and add to cart
@app.route('/menu', methods=['GET','POST'])
@login_required
def menu():
    items = models.get_menu_items()
    if request.method == 'POST':
        cart = session.get('cart', [])
        for item in items:
            qty_str = request.form.get(f'quantity_{item["id"]}', '0')
            try:
                qty = int(qty_str)
            except:
                qty = 0
            if qty > 0:
                found = next((c for c in cart if c['id']==item['id']), None)
                if found:
                    found['quantity'] += qty
                else:
                    cart.append({'id': item['id'], 'name': item['name'], 'price': float(item['price']), 'quantity': qty})
        session['cart'] = cart
        return redirect(url_for('cart_view'))
    return render_template('menu.html', items=items)

# add to cart from featured section (homepage)
@app.route('/add-to-cart-featured', methods=['POST'])
@login_required
def add_to_cart_featured():
    cart = session.get('cart', [])
    menu_items = models.get_menu_items()
    
    # Process each item in the form
    for idx, item in enumerate(menu_items, 1):
        qty_str = request.form.get(f'quantity_{idx}', '0')
        try:
            qty = int(qty_str)
        except:
            qty = 0
        
        if qty > 0:
            # Check if item already in cart
            found = next((c for c in cart if c['id'] == item['id']), None)
            if found:
                found['quantity'] += qty
            else:
                cart.append({
                    'id': item['id'],
                    'name': item['name'],
                    'price': float(item['price']),
                    'quantity': qty
                })
    
    session['cart'] = cart
    flash('Items added to cart!', 'success')
    return redirect(url_for('cart_view'))

# cart & place order (requires login)
@app.route('/cart', methods=['GET','POST'])
@login_required
def cart_view():
    cart = session.get('cart', [])
    if request.method == 'POST':
        if not cart:
            flash('Cart is empty', 'danger')
            return redirect(url_for('menu'))
        order_id = models.place_order(session['user_id'], cart)
        session.pop('cart', None)
        flash('Order placed successfully! Please complete payment.', 'success')
        return redirect(url_for('payment', order_id=order_id))
    return render_template('cart.html', cart=cart)

# remove item from cart
@app.route('/cart/remove/<int:item_index>')
@login_required
def remove_from_cart(item_index):
    cart = session.get('cart', [])
    
    # Validate item index
    if item_index < 0 or item_index >= len(cart):
        flash('Invalid item', 'danger')
        return redirect(url_for('cart_view'))
    
    # Remove item from cart
    removed_item = cart.pop(item_index)
    session['cart'] = cart
    
    flash(f'Removed {removed_item["name"]} from cart', 'success')
    return redirect(url_for('cart_view'))

# orders
@app.route('/orders')
@login_required
def orders():
    user_orders = models.get_orders_by_user(session['user_id'])
    return render_template('orders.html', orders=user_orders)

# booking (reservation_date/time)
@app.route('/booking', methods=['GET','POST'])
@login_required
def booking():
    if request.method == 'POST':
        table_id = request.form.get('table_id', '')
        reservation_date = request.form.get('date', '')
        reservation_time = request.form.get('time', '')
        
        # Validate table_id
        if not table_id:
            flash('Please select a table', 'danger')
            tables = models.get_available_tables()
            return render_template('booking.html', tables=tables)
        
        # Validate date
        if not reservation_date:
            flash('Please select a date', 'danger')
            tables = models.get_available_tables()
            return render_template('booking.html', tables=tables)
        
        is_valid, error_msg = validate_reservation_date(reservation_date)
        if not is_valid:
            flash(error_msg, 'danger')
            tables = models.get_available_tables()
            return render_template('booking.html', tables=tables)
        
        # Validate time
        if not reservation_time:
            flash('Please select a time', 'danger')
            tables = models.get_available_tables()
            return render_template('booking.html', tables=tables)
        
        # Check for booking conflicts
        has_conflict, conflicting_res = check_booking_conflict(table_id, reservation_date, reservation_time)
        if has_conflict:
            flash('This table is already booked for the selected date and time. Please choose another time.', 'danger')
            tables = models.get_available_tables()
            return render_template('booking.html', tables=tables)
        
        # No conflict - create reservation
        models.add_reservation(session['user_id'], table_id, reservation_date, reservation_time)
        flash('Reservation created successfully!', 'success')
        return redirect(url_for('index'))
    
    tables = models.get_available_tables()
    return render_template('booking.html', tables=tables)

# ----------------- admin routes -----------------
@app.route('/admin')
@admin_only
def admin_dashboard():
    menu = models.get_all_menu_items()
    tables = models.get_all_tables()
    reservations = models.get_all_reservations()
    orders = models.get_all_orders()
    return render_template('admin.html', menu=menu, tables=tables, reservations=reservations, orders=orders)

# analytics & reports
@app.route('/admin/analytics')
@admin_only
def analytics():
    # Get all data for analytics
    all_orders = models.get_all_orders()
    all_reservations = models.get_all_reservations()
    all_users = models.get_all_users()
    all_menu_items = models.get_all_menu_items()
    all_tables = models.get_all_tables()
    
    # Calculate metrics
    total_revenue = sum(order['total_price'] for order in all_orders) if all_orders else 0
    total_orders = len(all_orders) if all_orders else 0
    total_customers = len(all_users) if all_users else 0
    total_reservations = len(all_reservations) if all_reservations else 0
    total_menu_items = len(all_menu_items) if all_menu_items else 0
    total_tables = len(all_tables) if all_tables else 0
    avg_order_value = total_revenue / total_orders if total_orders > 0 else 0
    
    # Get top menu items
    top_menu_items = models.get_top_menu_items(5)
    
    # Get order status distribution
    order_status_dist = models.get_order_status_distribution()
    
    # Get recent orders and reservations
    recent_orders = all_orders[-10:] if all_orders else []
    recent_reservations = all_reservations[-10:] if all_reservations else []
    
    return render_template('analytics.html',
                         total_revenue=total_revenue,
                         total_orders=total_orders,
                         total_customers=total_customers,
                         total_reservations=total_reservations,
                         total_menu_items=total_menu_items,
                         total_tables=total_tables,
                         avg_order_value=avg_order_value,
                         top_menu_items=top_menu_items,
                         order_status_dist=order_status_dist,
                         recent_orders=recent_orders,
                         recent_reservations=recent_reservations)

# add menu item
@app.route('/admin/add_menu', methods=['POST'])
@admin_only
def admin_add_menu():
    name = request.form.get('name', '').strip()
    description = request.form.get('description', '').strip()
    price = request.form.get('price', '')
    
    # Validate name
    if not name:
        flash('Menu item name is required', 'danger')
        return redirect(url_for('admin_dashboard'))
    
    if len(name) > 100:
        flash('Menu item name must be less than 100 characters', 'danger')
        return redirect(url_for('admin_dashboard'))
    
    # Validate price
    is_valid, error_msg = validate_price(price)
    if not is_valid:
        flash(f'Invalid price: {error_msg}', 'danger')
        return redirect(url_for('admin_dashboard'))
    
    models.add_menu_item(name, description, price)
    flash('Menu item added successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

# update menu item
@app.route('/admin/update_menu', methods=['POST'])
@admin_only
def admin_update_menu():
    item_id = request.form['id']
    name = request.form['name']
    description = request.form.get('description','')
    price = request.form['price']
    availability = request.form.get('availability','available')
    models.update_menu_item(item_id, name, description, price, availability)
    flash('Menu updated')
    return redirect(url_for('admin_dashboard'))

# delete menu
@app.route('/admin/delete_menu/<int:item_id>')
@admin_only
def admin_delete_menu(item_id):
    models.delete_menu_item(item_id)
    flash('Menu item deleted')
    return redirect(url_for('admin_dashboard'))

# add table
@app.route('/admin/add_table', methods=['POST'])
@admin_only
def admin_add_table():
    capacity = request.form.get('capacity', '')
    
    # Validate capacity
    is_valid, error_msg = validate_capacity(capacity)
    if not is_valid:
        flash(f'Invalid capacity: {error_msg}', 'danger')
        return redirect(url_for('admin_dashboard'))
    
    models.add_table(capacity)
    flash('Table added successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

# update table status
@app.route('/admin/update_table', methods=['POST'])
@admin_only
def admin_update_table():
    table_id = request.form['id']
    capacity = request.form['capacity']
    status = request.form.get('status','available')
    models.update_table(table_id, capacity, status)
    flash('Table updated')
    return redirect(url_for('admin_dashboard'))

# delete table
@app.route('/admin/delete_table/<int:table_id>')
@admin_only
def admin_delete_table(table_id):
    models.delete_table(table_id)
    flash('Table deleted')
    return redirect(url_for('admin_dashboard'))

# update order status
@app.route('/admin/update_order', methods=['POST'])
@admin_only
def admin_update_order():
    order_id = request.form['id']
    status = request.form['status']
    models.update_order_status(order_id, status)
    flash('Order status updated')
    return redirect(url_for('admin_dashboard'))

# get cart count (JSON)
@app.route('/api/cart-count')
@login_required
def api_cart_count():
    cart = session.get('cart', [])
    cart_count = len(cart) if cart else 0
    return jsonify({'count': cart_count})

# get available time slots for a table on a specific date
@app.route('/api/available-slots/<int:table_id>/<date>')
@login_required
def api_available_slots(table_id, date):
    """Get available time slots for a table on a specific date"""
    try:
        # Validate date format
        is_valid, error_msg = validate_reservation_date(date)
        if not is_valid:
            return jsonify({'error': error_msg}), 400
        
        # Get available slots from models
        available_slots = models.get_available_time_slots(table_id, date)
        
        return jsonify({
            'table_id': table_id,
            'date': date,
            'available_slots': available_slots
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


#for reservation
# Admin: Update reservation status
@app.route('/admin/reservation/<int:res_id>/<action>')
@admin_only
def admin_update_reservation(res_id, action):
    if action not in ['confirmed','cancelled']:
        flash('Invalid action')
        return redirect(url_for('admin_dashboard'))

    models.update_reservation_status(res_id, action)
    flash(f'Reservation {action} successfully')
    return redirect(url_for('admin_dashboard'))

# ---------- Transaction Routes ----------
# View user transactions
@app.route('/transactions')
@login_required
def user_transactions():
    transactions = models.get_user_transactions(session['user_id'])
    return render_template('transactions.html', transactions=transactions)

# Process payment for order
@app.route('/payment/<int:order_id>', methods=['GET', 'POST'])
@login_required
def payment(order_id):
    order = models.get_all_orders()
    order = next((o for o in order if o['id'] == order_id and o['user_id'] == session['user_id']), None)
    
    if not order:
        flash('Order not found', 'danger')
        return redirect(url_for('orders'))
    
    transaction = models.get_order_transaction(order_id)
    
    if request.method == 'POST':
        payment_method = request.form.get('payment_method', 'card')
        
        if not payment_method:
            flash('Please select a payment method', 'danger')
            return render_template('payment.html', order=order, transaction=transaction)
        
        # Update transaction with payment method
        models.update_transaction_status(transaction['id'], 'completed', payment_method)
        
        # Update order status
        models.update_order_status(order_id, 'PR')  # Mark as Preparing
        
        flash('Payment successful! Your order is being prepared.', 'success')
        return redirect(url_for('orders'))
    
    # Convert Decimal to float for template
    if order:
        order['total_price'] = float(order['total_price'])
    
    return render_template('payment.html', order=order, transaction=transaction)

# Admin: View all transactions
@app.route('/admin/transactions')
@admin_only
def admin_transactions():
    transactions = models.get_all_transactions()
    summary = models.get_transaction_summary()
    return render_template('admin_transactions.html', transactions=transactions, summary=summary)

# Admin: Update transaction status
@app.route('/admin/transaction/<int:transaction_id>/status', methods=['POST'])
@admin_only
def admin_update_transaction(transaction_id):
    status = request.form.get('status', 'pending')
    payment_method = request.form.get('payment_method')
    
    models.update_transaction_status(transaction_id, status, payment_method)
    flash('Transaction updated successfully', 'success')
    return redirect(url_for('admin_transactions'))


if __name__ == '__main__':
    app.run(debug=True)
