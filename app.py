from flask import Flask, render_template, request, jsonify, redirect, url_for, session, flash
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from datetime import datetime
import sqlite3
import hashlib
from functools import wraps

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, 'templates'),
    static_folder=os.path.join(BASE_DIR, 'static'),
    static_url_path='/static',
)
app.secret_key = 'your-secret-key-here'  # Change this to a secure secret key

# Database setup
def get_db_connection() -> sqlite3.Connection:
    """Create a SQLite connection with sane defaults for concurrency."""
    conn = sqlite3.connect(
        'users.db',
        timeout=30.0,
        check_same_thread=False,
    )
    # Improve concurrency and reduce lock errors
    conn.execute('PRAGMA journal_mode=WAL;')
    conn.execute('PRAGMA busy_timeout=30000;')
    conn.execute('PRAGMA synchronous=NORMAL;')
    return conn


def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            email TEXT NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()

    # If an old table exists with UNIQUE constraints, migrate to allow reuse
    try:
        table_sql_row = cursor.execute(
            "SELECT sql FROM sqlite_master WHERE type='table' AND name='users'"
        ).fetchone()
        table_sql = table_sql_row[0] if table_sql_row else ''
        if 'UNIQUE' in (table_sql or '').upper():
            cursor.execute('BEGIN')
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS users_new (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL,
                    email TEXT NOT NULL,
                    password TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            cursor.execute('''
                INSERT INTO users_new (id, username, email, password, created_at)
                SELECT id, username, email, password, created_at FROM users
            ''')
            cursor.execute('DROP TABLE users')
            cursor.execute('ALTER TABLE users_new RENAME TO users')
            conn.commit()
    except Exception:
        # If anything fails during detection/migration, ignore silently so app still runs
        conn.rollback()

    conn.close()

# Initialize database
init_db()

# Utility function to reset database (uncomment if needed)
def reset_db():
    """Reset database - use only if needed"""
    import os
    if os.path.exists('users.db'):
        os.remove('users.db')
    init_db()
    print("Database reset successfully!")

# Uncomment the line below to reset database if needed
# reset_db()

# Sample products data (prices in INR, kept affordable)
products = [
    {
        'id': 1,
        'name': 'Wireless Headphones',
        'price': 1999.00,
        'image': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=300',
        'description': 'High-quality wireless headphones with noise cancellation'
    },
    {
        'id': 2,
        'name': 'Smartphone',
        'price': 14999.00,
        'image': 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=300',
        'description': 'Latest smartphone with advanced features'
    },
    {
        'id': 3,
        'name': 'Laptop',
        'price': 39999.00,
        'image': 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=300',
        'description': 'Powerful laptop for work and gaming'
    },
    {
        'id': 4,
        'name': 'Smart Watch',
        'price': 2999.00,
        'image': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=300',
        'description': 'Fitness and health tracking smartwatch'
    },
    {
        'id': 5,
        'name': 'Camera',
        'price': 9999.00,
        'image': 'https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=300',
        'description': 'Professional DSLR camera for photography'
    },
    {
        'id': 6,
        'name': 'Gaming Console',
        'price': 17999.00,
        'image': 'https://images.unsplash.com/photo-1486401899868-0e435ed85128?w=300',
        'description': 'Next-gen gaming console for ultimate gaming experience'
    },
    {
        'id': 7,
        'name': 'Bluetooth Speaker',
        'price': 1499.00,
        'image': 'https://images.unsplash.com/photo-1519677100203-a0e668c92439?w=300',
        'description': 'Portable Bluetooth speaker with deep bass'
        },
    {
        'id': 8,
        'name': 'Power Bank 10000mAh',
        'price': 999.00,
        'image': 'https://images.unsplash.com/photo-1586462952226-2f2f9c8c4a8b?w=300',
        'description': 'Compact power bank for on-the-go charging'
    },
    {
        'id': 9,
        'name': 'USB-C Fast Charger',
        'price': 699.00,
        'image': 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=300',
        'description': '20W fast charger for phones and tablets'
    },
    {
        'id': 10,
        'name': 'Wireless Mouse',
        'price': 499.00,
        'image': 'https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=300',
        'description': 'Ergonomic wireless mouse with long battery life'
    }
]

def hash_password(password):
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def login_required(f):
    """Decorator to require login for certain routes"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def send_order_email(order_data):
    """Send order details to email"""
    try:
        # Email configuration
        sender_email = "dharmishtajoshi5@gmail.com"  # Replace with your Gmail address
        sender_password = "wimqlagsjyyeuryr"   # Replace with your Gmail app password
        # Owner recipient(s): set env OWNER_EMAILS="owner1@gmail.com,owner2@gmail.com" to add multiple
        owner_emails = [e.strip() for e in os.getenv('OWNER_EMAILS', 'joshitirth76@gmail.com').split(',') if e.strip()]
        
        # Create message
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = ", ".join(owner_emails)
        msg['Subject'] = f"New Order - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        # Make replies go to customer
        try:
            customer_email = (order_data or {}).get('email')
            if customer_email:
                msg.add_header('Reply-To', customer_email)
        except Exception:
            pass
        
        # Create email body
        body = f"""
        New Order Received!
        
        Customer Details:
        Name: {order_data['name']}
        Email: {order_data['email']}
        Phone: {order_data['phone']}
        
        Address:
        Street: {order_data['street']}
        City: {order_data['city']}
        State: {order_data['state']}
        Zip Code: {order_data['zipcode']}
        
        Order Items:
        """
        
        total = 0
        for item in order_data['items']:
            product = next((p for p in products if p['id'] == item['id']), None)
            if product:
                body += f"- {product['name']} x{item['quantity']} = ₹{product['price'] * item['quantity']:.2f}\n"
                total += product['price'] * item['quantity']
        
        body += f"\nTotal Amount: ₹{total:.2f}"
        
        msg.attach(MIMEText(body, 'plain'))
        
        # Send email
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, sender_password)
        text = msg.as_string()
        server.sendmail(sender_email, owner_emails, text)
        server.quit()
        
        return True
    except Exception as e:
        print(f"Email error: {e}")
        print(f"Error type: {type(e)}")
        import traceback
        print(f"Full traceback: {traceback.format_exc()}")
        return False

@app.route('/')
def welcome():
    # Check if user is logged in
    if 'user_id' in session:
        # If logged in, redirect to home page
        return redirect(url_for('home'))
    return render_template('welcome.html')

@app.route('/home')
def home():
    # Check if user is logged in
    if 'user_id' not in session:
        # If not logged in, redirect to welcome page
        return redirect(url_for('welcome'))
    return render_template('index.html', products=products)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']
        
        # Validation
        if not username or not email or not password:
            flash('All fields are required!', 'error')
            return render_template('register.html')
        
        if password != confirm_password:
            flash('Passwords do not match!', 'error')
            return render_template('register.html')
        
        if len(password) < 6:
            flash('Password must be at least 6 characters long!', 'error')
            return render_template('register.html')
        
        # Hash password
        hashed_password = hash_password(password)
        
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO users (username, email, password) VALUES (?, ?, ?)',
                (username, email, hashed_password)
            )
            conn.commit()
            conn.close()

            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))

        except Exception as e:
            # With UNIQUE removed, we should not normally hit IntegrityError
            flash(f'Registration failed: {str(e)}', 'error')
            return render_template('register.html')
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if not username or not password:
            flash('Username and password are required!', 'error')
            return render_template('login.html')
        
        # Hash password for comparison
        hashed_password = hash_password(password)
        
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute(
                'SELECT id, username FROM users WHERE username = ? AND password = ?',
                (username, hashed_password)
            )
            user = cursor.fetchone()
            conn.close()
            
            if user:
                session['user_id'] = user[0]
                session['username'] = user[1]
                flash(f'Welcome back, {user[1]}!', 'success')
                return redirect(url_for('home'))
            else:
                flash('Invalid username or password!', 'error')
                return render_template('login.html')
                   
        except Exception as e:
            flash(f'Login failed: {str(e)}', 'error')
            return render_template('login.html')
        
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out successfully!', 'success')
    return redirect(url_for('welcome'))

@app.route('/profile')
@login_required
def profile():
    return render_template('profile.html')

@app.route('/api/products')
def get_products():
    return jsonify(products)

@app.route('/api/place-order', methods=['POST'])
@login_required
def place_order():
    try:
        order_data = request.json
        
        # Send email notification
        email_sent = send_order_email(order_data)
        
        if email_sent:
            return jsonify({'success': True, 'message': 'Order placed successfully! Check your email for confirmation.'})
        else:
            return jsonify({'success': False, 'message': 'Order placed but email notification failed.'})
    
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error placing order: {str(e)}'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
