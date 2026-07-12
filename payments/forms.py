from django import forms


class DummyCardPaymentForm(forms.Form):
    card_name = forms.CharField(
        label='Name on Card', max_length=100,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'John Doe'}))
    card_number = forms.CharField(
        label='Card Number', max_length=19, min_length=12,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '4242 4242 4242 4242', 'maxlength': '19'}))
    expiry = forms.CharField(
        label='Expiry (MM/YY)', max_length=5,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'MM/YY'}))
    cvv = forms.CharField(
        label='CVV', max_length=4, min_length=3,
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': '123'}, render_value=False))

    def clean_card_number(self):
        number = self.cleaned_data['card_number'].replace(' ', '')
        if not number.isdigit() or not (12 <= len(number) <= 19):
            raise forms.ValidationError('Enter a valid card number.')
        return number

    def clean_cvv(self):
        cvv = self.cleaned_data['cvv']
        if not cvv.isdigit():
            raise forms.ValidationError('CVV must be numeric.')
        return cvv
