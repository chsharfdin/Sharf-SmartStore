// ===== Sharf-SmartStore - Client-side Form Validation =====
// Uses Bootstrap 5's native validation styling combined with custom checks.

(function () {
    'use strict';

    document.addEventListener('DOMContentLoaded', function () {
        var forms = document.querySelectorAll('.needs-validation');

        Array.prototype.slice.call(forms).forEach(function (form) {
            form.addEventListener('submit', function (event) {
                var valid = true;

                // Native HTML5 validity check
                if (!form.checkValidity()) {
                    valid = false;
                }

                // Password confirmation check (registration / password change forms)
                var pass1 = form.querySelector('[name="password1"], [name="new_password1"]');
                var pass2 = form.querySelector('[name="password2"], [name="new_password2"]');
                if (pass1 && pass2 && pass1.value !== pass2.value) {
                    pass2.setCustomValidity('Passwords do not match.');
                    valid = false;
                } else if (pass2) {
                    pass2.setCustomValidity('');
                }

                // Email format sanity check
                var emailField = form.querySelector('[type="email"]');
                if (emailField && emailField.value) {
                    var emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
                    if (!emailPattern.test(emailField.value)) {
                        emailField.setCustomValidity('Enter a valid email address.');
                        valid = false;
                    } else {
                        emailField.setCustomValidity('');
                    }
                }

                if (!valid) {
                    event.preventDefault();
                    event.stopPropagation();
                }

                form.classList.add('was-validated');
            }, false);
        });

        // Card number formatting (groups of 4) on the dummy payment form
        var cardNumberInput = document.querySelector('input[name="card_number"]');
        if (cardNumberInput) {
            cardNumberInput.addEventListener('input', function () {
                var digits = cardNumberInput.value.replace(/\D/g, '').slice(0, 19);
                cardNumberInput.value = digits.replace(/(.{4})/g, '$1 ').trim();
            });
        }

        // Expiry MM/YY auto-formatting
        var expiryInput = document.querySelector('input[name="expiry"]');
        if (expiryInput) {
            expiryInput.addEventListener('input', function () {
                var digits = expiryInput.value.replace(/\D/g, '').slice(0, 4);
                if (digits.length > 2) {
                    expiryInput.value = digits.slice(0, 2) + '/' + digits.slice(2);
                } else {
                    expiryInput.value = digits;
                }
            });
        }
    });
})();
