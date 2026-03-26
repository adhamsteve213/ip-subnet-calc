from django import forms


class IPCalculatorForm(forms.Form):
    ip_address = forms.CharField(
        label='IP Address',
        max_length=18,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '192.168.1.0',
            'autocomplete': 'off'
        })
    )
    subnet_mask = forms.CharField(
        label='Subnet Mask or CIDR',
        max_length=20,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '255.255.255.0 or /24',
            'autocomplete': 'off'
        })
    )

