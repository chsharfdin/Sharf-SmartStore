// ===== Sharf-SmartStore - Main JS =====

document.addEventListener('DOMContentLoaded', function () {
    // Auto-dismiss alerts after 4 seconds
    document.querySelectorAll('.alert').forEach(function (alert) {
        setTimeout(function () {
            var closeBtn = alert.querySelector('.btn-close');
            if (closeBtn) closeBtn.click();
        }, 4000);
    });

    // Product gallery thumbnail click swaps main image
    document.querySelectorAll('.thumb-img').forEach(function (thumb) {
        thumb.addEventListener('click', function () {
            var mainImg = document.querySelector('.product-detail-img');
            if (mainImg) mainImg.src = thumb.src;
        });
    });

    // Wishlist toggle buttons (AJAX)
    function getCookie(name) {
        var cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            var cookies = document.cookie.split(';');
            for (var i = 0; i < cookies.length; i++) {
                var cookie = cookies[i].trim();
                if (cookie.substring(0, name.length + 1) === (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }
    var csrftoken = getCookie('csrftoken');

    function toggleWishlist(slug, iconEl) {
        fetch('/shop/wishlist/toggle/' + slug + '/', {
            method: 'POST',
            headers: {
                'X-CSRFToken': csrftoken,
                'X-Requested-With': 'XMLHttpRequest',
                'Content-Type': 'application/x-www-form-urlencoded',
            },
        })
        .then(function (response) {
            if (response.redirected && response.url.includes('/accounts/login/')) {
                window.location.href = '/accounts/login/';
                return null;
            }
            return response.json();
        })
        .then(function (data) {
            if (!data || !iconEl) return;
            if (data.wishlisted) {
                iconEl.classList.remove('fa-regular');
                iconEl.classList.add('fa-solid');
            } else {
                iconEl.classList.remove('fa-solid');
                iconEl.classList.add('fa-regular');
            }
        })
        .catch(function (err) { console.error('Wishlist toggle failed', err); });
    }

    document.querySelectorAll('.wishlist-toggle-btn, .wishlist-toggle-btn-lg').forEach(function (btn) {
        btn.addEventListener('click', function (e) {
            e.preventDefault();
            var slug = btn.getAttribute('data-slug');
            var icon = btn.querySelector('i');
            toggleWishlist(slug, icon);
        });
    });
});
