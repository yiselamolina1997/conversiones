from django import forms

class BinaryForm(forms.Form):
    binary_number = forms.CharField(
        label='Número binario',
        max_length=32,
        widget=forms.TextInput(attrs={'placeholder': 'Ejemplo: 101010', 'class': 'input-field'})
    )

    def clean_binary_number(self):
        data = self.cleaned_data['binary_number']
        if not all(char in '01' for char in data):
            raise forms.ValidationError('Por favor ingrese solo dígitos binarios (0 o 1).')
        return data
