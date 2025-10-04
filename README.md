# TechStore - E-commerce Website

A modern, responsive e-commerce website built with HTML, CSS, JavaScript frontend and Flask Python backend. Features include product catalog, shopping cart, order management, and email notifications.

## Features

- 🛍️ **Product Catalog**: Browse through various electronics products
- 🛒 **Shopping Cart**: Add/remove items, adjust quantities
- 📱 **Responsive Design**: Works perfectly on desktop, tablet, and mobile
- 📧 **Email Notifications**: Automatic order confirmation emails
- 💳 **Order Management**: Complete order form with address details
- 🎨 **Modern UI**: Beautiful gradient design with smooth animations
- ⚡ **Fast Performance**: Optimized for speed and user experience

## Tech Stack

- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Backend**: Python Flask
- **Styling**: Custom CSS with responsive design
- **Icons**: Font Awesome
- **Images**: Unsplash (high-quality product images)

## Installation & Setup

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Step 1: Clone or Download

Download all files to your local machine.

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Configure Email Settings

Edit the `app.py` file and update the email configuration:

```python
# In app.py, update these lines:
sender_email = "your-email@gmail.com"  # Replace with your Gmail
sender_password = "your-app-password"   # Replace with your Gmail app password
receiver_email = "your-email@gmail.com" # Replace with your email
```

**Important**: For Gmail, you need to:
1. Enable 2-factor authentication
2. Generate an "App Password" (not your regular password)
3. Use the app password in the configuration

### Step 4: Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## Project Structure

```
TechStore/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── templates/
│   └── index.html        # Main HTML template
└── static/
    ├── style.css         # CSS styles
    └── script.js         # JavaScript functionality
```

## How to Use

1. **Browse Products**: View the product catalog on the homepage
2. **Add to Cart**: Click "Add to Cart" on any product
3. **View Cart**: Click the cart icon in the header
4. **Place Order**: Click "Place Order" in the cart
5. **Fill Details**: Complete the order form with your information
6. **Submit**: Your order will be sent to your email

## Email Configuration

The application sends order details to your email. To set this up:

1. **Gmail Setup**:
   - Go to your Google Account settings (https://myaccount.google.com/)
   - Enable 2-factor authentication
   - Go to Security → App passwords
   - Generate a new app password for "Mail"
   - Copy the 16-character password

2. **Update app.py**:
   ```python
   sender_email = "your-email@gmail.com"  # Your Gmail address
   sender_password = "your-app-password"   # The 16-character app password
   receiver_email = "your-email@gmail.com" # Where to send order notifications
   ```

3. **Test Email Configuration**:
   ```bash
   python test_email.py
   ```
   This will test if your email settings are working correctly.

**Note**: If you see "fail" messages, it's usually because the email configuration is not set up properly. Follow the steps above to fix this.

## Features in Detail

### Product Catalog
- 6 sample electronics products
- High-quality images from Unsplash
- Product descriptions and pricing
- Responsive grid layout

### Shopping Cart
- Add/remove items
- Adjust quantities
- Real-time total calculation
- Persistent cart state

### Order Form
- Customer information collection
- Address details
- Order summary
- Form validation

### Email Notifications
- Automatic order confirmation
- Detailed order information
- Customer and address details
- Product list with totals

### Responsive Design
- Mobile-first approach
- Tablet and desktop optimized
- Touch-friendly interface
- Smooth animations

## Customization

### Adding Products
Edit the `products` list in `app.py`:

```python
products = [
    {
        'id': 1,
        'name': 'Product Name',
        'price': 99.99,
        'image': 'image-url',
        'description': 'Product description'
    },
    # Add more products...
]
```

### Styling
- Edit `static/style.css` for visual changes
- Modify colors, fonts, and layout
- Add custom animations

### Functionality
- Edit `static/script.js` for behavior changes
- Add new features like search, filters
- Modify cart and order logic

## Troubleshooting

### Common Issues

1. **Email not sending**:
   - Check Gmail app password
   - Verify 2-factor authentication is enabled
   - Check internet connection

2. **Flask not starting**:
   - Ensure Python 3.7+ is installed
   - Install requirements: `pip install -r requirements.txt`
   - Check port 5000 is available

3. **Static files not loading**:
   - Ensure `static/` folder exists
   - Check file permissions
   - Clear browser cache

### Error Messages

- **"Module not found"**: Run `pip install -r requirements.txt`
- **"Port already in use"**: Change port in `app.py` or kill existing process
- **"Email error"**: Check email configuration in `app.py`

## Security Notes

- Never commit email passwords to version control
- Use environment variables for sensitive data in production
- Enable HTTPS in production
- Validate all user inputs

## Browser Support

- Chrome (recommended)
- Firefox
- Safari
- Edge
- Mobile browsers

## Performance Tips

- Optimize images for web
- Use CDN for external resources
- Enable browser caching
- Minimize CSS/JS files for production

## Future Enhancements

- User authentication
- Payment gateway integration
- Product reviews and ratings
- Inventory management
- Admin dashboard
- Database integration
- Search and filtering
- Wishlist functionality

## License

This project is open source and available under the MIT License.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review the code comments
3. Test with different browsers
4. Check console for JavaScript errors

---

**Happy Shopping! 🛍️**
