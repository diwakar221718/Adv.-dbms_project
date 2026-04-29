// Update cart badge count
function updateCartBadge() {
  const cart = JSON.parse(sessionStorage.getItem('cart') || '[]');
  const badge = document.querySelector('.cart-badge');
  if (badge) {
    const totalItems = cart.reduce((sum, item) => sum + (item.quantity || 1), 0);
    badge.textContent = totalItems;
  }
}

// Get cart count from session
function getCartCount() {
  const badge = document.querySelector('.cart-badge');
  if (badge) {
    // Try to get from session storage first
    const cart = JSON.parse(sessionStorage.getItem('cart') || '[]');
    const count = cart.reduce((sum, item) => sum + (item.quantity || 1), 0);
    badge.textContent = count || '0';
  }
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
  getCartCount();
  
  // Auto-hide alerts after 5 seconds
  const alerts = document.querySelectorAll('.alert');
  alerts.forEach(alert => {
    setTimeout(() => {
      const bsAlert = new bootstrap.Alert(alert);
      bsAlert.close();
    }, 5000);
  });
});

// Update cart when form is submitted
document.addEventListener('submit', function(e) {
  if (e.target.method === 'POST' && e.target.action.includes('/menu')) {
    setTimeout(() => {
      getCartCount();
    }, 100);
  }
});

// Smooth scroll for anchor links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
  anchor.addEventListener('click', function (e) {
    e.preventDefault();
    const target = document.querySelector(this.getAttribute('href'));
    if (target) {
      target.scrollIntoView({ behavior: 'smooth' });
    }
  });
});
