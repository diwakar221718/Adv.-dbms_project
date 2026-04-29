import pymysql
import re
from datetime import datetime
from config import DB_CONFIG


# ---------- Validation Functions ----------
def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_price(price):
    """Validate menu item price"""
    try:
        p = float(price)
        if p <= 0:
            return False, "Price must be greater than 0"
        if p > 10000:
            return False, "Price cannot exceed 10000"
        return True, ""
    except:
        return False, "Price must be a valid number"


def validate_capacity(capacity):
    """Validate table capacity"""
    try:
        cap = int(capacity)
        if cap < 1:
            return False, "Capacity must be at least 1"
        if cap > 100:
            return False, "Capacity cannot exceed 100"
        return True, ""
    except:
        return False, "Capacity must be a number"


def validate_reservation_date(date_str):
    """Validate reservation date is not in past"""
    try:
        res_date = datetime.strptime(date_str, '%Y-%m-%d').date()
        today = datetime.now().date()
        if res_date < today:
            return False, "Cannot book for past dates"
        return True, ""
    except:
        return False, "Invalid date format (use YYYY-MM-DD)"


def validate_cart_items(cart):
    """Validate all items in cart exist in menu_items table"""
    # cart is a list of dicts: [{'id': 1, 'quantity': 2, 'price': 10.0}, ...]
    # Returns (bool, str) tuple
    
    # Check that cart is not empty
    if not cart:
        return False, "Cart is empty"
    
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            for item in cart:
                # Check that item has required keys
                if 'id' not in item or 'quantity' not in item or 'price' not in item:
                    return False, "Item missing required fields (id, quantity, price)"
                
                # Verify quantity is positive integer
                try:
                    qty = int(item['quantity'])
                    if qty <= 0:
                        return False, "Quantity must be a positive integer"
                except (ValueError, TypeError):
                    return False, "Quantity must be a positive integer"
                
                # Verify price is positive number
                try:
                    price = float(item['price'])
                    if price <= 0:
                        return False, "Price must be a positive number"
                except (ValueError, TypeError):
                    return False, "Price must be a positive number"
                
                # Query menu_items table to verify item exists
                cursor.execute("SELECT id FROM menu_items WHERE id=%s", (item['id'],))
                result = cursor.fetchone()
                if not result:
                    return False, f"Item with id {item['id']} does not exist in menu"
        
        return True, ""
    finally:
        conn.close()


def get_connection():
    return pymysql.connect(
        host=DB_CONFIG['host'],
        user=DB_CONFIG['user'],
        password=DB_CONFIG['password'],
        database=DB_CONFIG['database'],
        cursorclass=pymysql.cursors.DictCursor
    )


# ---------- Users ----------
def add_user(name, email, password, is_admin=0):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO users (name,email,password,is_admin) VALUES (%s,%s,%s,%s)",
                (name, email, password, is_admin)
            )
        conn.commit()
    finally:
        conn.close()

def get_user_by_email(email):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
            return cursor.fetchone()
    finally:
        conn.close()

# ---------- Tables ----------
def get_available_tables():
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM tables WHERE status='available'")
            return cursor.fetchall()
    finally:
        conn.close()

def get_all_tables():
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM tables")
            return cursor.fetchall()
    finally:
        conn.close()

def add_table(capacity):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("INSERT INTO tables (capacity) VALUES (%s)", (capacity,))
        conn.commit()
    finally:
        conn.close()

def update_table(table_id, capacity, status='available'):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("UPDATE tables SET capacity=%s, status=%s WHERE id=%s", (capacity, status, table_id))
        conn.commit()
        return True
    except:
        return False
    finally:
        conn.close()

def check_booking_conflict(table_id, reservation_date, reservation_time):
    """Check if table is available for the given date and time"""
    # Returns (False, None) if no conflict
    # Returns (True, conflicting_reservation) if conflict exists
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT * FROM reservations 
                WHERE table_id=%s AND reservation_date=%s AND reservation_time=%s AND status != 'cancelled'
            """, (table_id, reservation_date, reservation_time))
            result = cursor.fetchone()
            if result:
                return (True, result)
            else:
                return (False, None)
    finally:
        conn.close()

def delete_table(table_id):
    """Delete a table from the tables table"""
    # Returns True on success
    # Returns False on failure
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM tables WHERE id=%s", (table_id,))
        conn.commit()
        return True
    except:
        return False
    finally:
        conn.close()

# ---------- Reservations ----------
def add_reservation(user_id, table_id, reservation_date, reservation_time):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO reservations (user_id,table_id,reservation_date,reservation_time) VALUES (%s,%s,%s,%s)",
                (user_id, table_id, reservation_date, reservation_time)
            )
        conn.commit()
    finally:
        conn.close()

def get_reservations_by_user(user_id):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT r.*, t.capacity
                FROM reservations r JOIN tables t ON r.table_id = t.id
                WHERE r.user_id=%s
                ORDER BY r.created_at DESC
            """, (user_id,))
            return cursor.fetchall()
    finally:
        conn.close()

def get_all_reservations():
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT r.*, u.name as user_name, t.capacity
                FROM reservations r
                JOIN users u ON r.user_id=u.id
                JOIN tables t ON r.table_id=t.id
                ORDER BY r.created_at DESC
            """)
            return cursor.fetchall()
    finally:
        conn.close()

# ---------- Menu ----------
def get_menu_items():
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM menu_items WHERE availability='available'")
            return cursor.fetchall()
    finally:
        conn.close()

def get_all_menu_items():
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM menu_items ORDER BY id DESC")
            return cursor.fetchall()
    finally:
        conn.close()

def add_menu_item(name, description, price):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO menu_items (name,description,price,availability) VALUES (%s,%s,%s,%s)",
                (name, description, price, 'available')
            )
        conn.commit()
    finally:
        conn.close()

def update_menu_item(item_id, name, description, price, availability):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "UPDATE menu_items SET name=%s,description=%s,price=%s,availability=%s WHERE id=%s",
                (name, description, price, availability, item_id)
            )
        conn.commit()
    finally:
        conn.close()

def delete_menu_item(item_id):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM menu_items WHERE id=%s", (item_id,))
        conn.commit()
    finally:
        conn.close()

# ---------- Orders ----------
def place_order(user_id, cart):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            # Start transaction
            conn.begin()
            
            total = sum(item['price'] * item['quantity'] for item in cart)
            
            # Insert order
            cursor.execute("INSERT INTO orders (user_id,total_price,status) VALUES (%s,%s,%s)", 
                          (user_id, total, 'P'))
            order_id = cursor.lastrowid
            
            # Insert order items
            for item in cart:
                cursor.execute(
                    "INSERT INTO order_items (order_id,item_id,quantity) VALUES (%s,%s,%s)",
                    (order_id, item['id'], item['quantity'])
                )
            
            # Create transaction record
            cursor.execute("""
                INSERT INTO transactions (order_id, user_id, amount, payment_method, status, transaction_type)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (order_id, user_id, total, 'pending', 'pending', 'order'))
            
            # Commit transaction
            conn.commit()
            return order_id
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()

def get_orders_by_user(user_id):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM orders WHERE user_id=%s ORDER BY created_at DESC", (user_id,))
            return cursor.fetchall()
    finally:
        conn.close()

def get_all_orders():
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT o.*, u.name FROM orders o JOIN users u ON o.user_id=u.id ORDER BY o.created_at DESC")
            return cursor.fetchall()
    finally:
        conn.close()

def update_order_status(order_id, status):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("UPDATE orders SET status=%s WHERE id=%s", (status, order_id))
        conn.commit()
    finally:
        conn.close()

def get_order_items(order_id):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT oi.*, m.name, m.price
                FROM order_items oi JOIN menu_items m ON oi.item_id = m.id
                WHERE oi.order_id=%s
            """, (order_id,))
            return cursor.fetchall()
    finally:
        conn.close()

def get_order_with_items(order_id):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT o.*, u.name as customer_name
                FROM orders o JOIN users u ON o.user_id=u.id
                WHERE o.id=%s
            """, (order_id,))
            order = cursor.fetchone()
            if order:
                order['items'] = get_order_items(order_id)
            return order
    finally:
        conn.close()



def update_reservation_status(res_id, status):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("UPDATE reservations SET status=%s WHERE id=%s", (status, res_id))
            conn.commit()
    finally:
        conn.close()



# ---------- Analytics ----------
def get_all_users():
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM users")
            return cursor.fetchall()
    finally:
        conn.close()

def get_top_menu_items(limit=5):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT m.id, m.name, COUNT(oi.id) as order_count, SUM(oi.quantity * m.price) as revenue
                FROM menu_items m
                LEFT JOIN order_items oi ON m.id = oi.item_id
                GROUP BY m.id, m.name
                ORDER BY order_count DESC
                LIMIT %s
            """, (limit,))
            return cursor.fetchall()
    finally:
        conn.close()

def get_order_status_distribution():
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT status, COUNT(*) as count
                FROM orders
                GROUP BY status
            """)
            results = cursor.fetchall()
            # Convert to dictionary
            dist = {}
            for row in results:
                status = row['status'] or 'Pending'
                dist[status] = row['count']
            return dist
    finally:
        conn.close()

# ---------- Transactions ----------
def create_transaction(order_id, user_id, amount, payment_method='pending', status='pending'):
    """Create a new transaction record"""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                INSERT INTO transactions (order_id, user_id, amount, payment_method, status, transaction_type)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (order_id, user_id, amount, payment_method, status, 'order'))
            conn.commit()
            return cursor.lastrowid
    finally:
        conn.close()

def get_transaction(transaction_id):
    """Get transaction details"""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT * FROM transactions WHERE id=%s
            """, (transaction_id,))
            return cursor.fetchone()
    finally:
        conn.close()

def get_order_transaction(order_id):
    """Get transaction for an order"""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT * FROM transactions WHERE order_id=%s
            """, (order_id,))
            return cursor.fetchone()
    finally:
        conn.close()

def get_user_transactions(user_id):
    """Get all transactions for a user"""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT t.*, o.total_price, o.status as order_status
                FROM transactions t
                JOIN orders o ON t.order_id = o.id
                WHERE t.user_id=%s
                ORDER BY t.created_at DESC
            """, (user_id,))
            return cursor.fetchall()
    finally:
        conn.close()

def get_all_transactions():
    """Get all transactions (admin)"""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT t.*, u.name, o.total_price, o.status as order_status
                FROM transactions t
                JOIN users u ON t.user_id = u.id
                JOIN orders o ON t.order_id = o.id
                ORDER BY t.created_at DESC
            """)
            return cursor.fetchall()
    finally:
        conn.close()

def update_transaction_status(transaction_id, status, payment_method=None):
    """Update transaction status"""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            if payment_method:
                cursor.execute("""
                    UPDATE transactions 
                    SET status=%s, payment_method=%s, updated_at=NOW()
                    WHERE id=%s
                """, (status, payment_method, transaction_id))
            else:
                cursor.execute("""
                    UPDATE transactions 
                    SET status=%s, updated_at=NOW()
                    WHERE id=%s
                """, (status, transaction_id))
            conn.commit()
    finally:
        conn.close()

def get_transaction_summary():
    """Get transaction summary for dashboard"""
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            # Total revenue
            cursor.execute("SELECT SUM(amount) as total FROM transactions WHERE status='completed'")
            total_revenue = cursor.fetchone()['total'] or 0
            
            # Pending transactions
            cursor.execute("SELECT COUNT(*) as count FROM transactions WHERE status='pending'")
            pending_count = cursor.fetchone()['count']
            
            # Completed transactions
            cursor.execute("SELECT COUNT(*) as count FROM transactions WHERE status='completed'")
            completed_count = cursor.fetchone()['count']
            
            # Failed transactions
            cursor.execute("SELECT COUNT(*) as count FROM transactions WHERE status='failed'")
            failed_count = cursor.fetchone()['count']
            
            # Payment method breakdown
            cursor.execute("""
                SELECT payment_method, COUNT(*) as count, SUM(amount) as total
                FROM transactions
                WHERE status='completed'
                GROUP BY payment_method
            """)
            payment_methods = cursor.fetchall()
            
            return {
                'total_revenue': float(total_revenue),
                'pending_count': pending_count,
                'completed_count': completed_count,
                'failed_count': failed_count,
                'payment_methods': payment_methods
            }
    finally:
        conn.close()

def get_available_time_slots(table_id, date_str):
    """Get available time slots for a table on a specific date"""
    # Define standard time slots (e.g., 11:00, 12:00, 13:00, ..., 22:00)
    all_slots = [
        '11:00', '11:30', '12:00', '12:30', '13:00', '13:30', '14:00', '14:30',
        '15:00', '15:30', '16:00', '16:30', '17:00', '17:30', '18:00', '18:30',
        '19:00', '19:30', '20:00', '20:30', '21:00', '21:30', '22:00'
    ]
    
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            # Get all booked slots for this table on this date
            cursor.execute("""
                SELECT reservation_time FROM reservations 
                WHERE table_id=%s AND reservation_date=%s AND status != 'cancelled'
            """, (table_id, date_str))
            booked_slots = [row['reservation_time'] for row in cursor.fetchall()]
        
        # Return available slots (all slots minus booked slots)
        available_slots = [slot for slot in all_slots if slot not in booked_slots]
        return available_slots
    finally:
        conn.close()
