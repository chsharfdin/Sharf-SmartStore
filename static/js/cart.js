// ===== Sharf-SmartStore - Cart JS =====
// Adds quick +/- stepper behaviour to quantity inputs on the cart page.

document.addEventListener('DOMContentLoaded', function () {
    document.querySelectorAll('.qty-input').forEach(function (input) {
        input.addEventListener('change', function () {
            var min = parseInt(input.getAttribute('min') || '1', 10);
            var max = parseInt(input.getAttribute('max') || '9999', 10);
            var val = parseInt(input.value, 10);

            if (isNaN(val) || val < min) {
                val = min;
            }
            if (val > max) {
                val = max;
                alert('Only ' + max + ' units available in stock.');
            }
            input.value = val;
        });
    });

    // Confirm before removing an item from the cart
    document.querySelectorAll('.cart-table form[action*="remove"]').forEach(function (form) {
        form.addEventListener('submit', function (e) {
            if (!confirm('Remove this item from your cart?')) {
                e.preventDefault();
            }
        });
    });
});
