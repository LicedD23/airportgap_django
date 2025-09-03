from django import forms
#validaciones adicionales para los codigos IATA

class AirportDistanceForm(forms.Form):
    aeropuerto_origen = forms.CharField(
        max_length=3,
        min_length=3,
        widget=forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'Ej: BOG',
            'pattern':'[A-Z]{3}',
            'title':'Ingrese codigo IATA de 3 letras'
        }),
        label='Aeropuerto de Origen (Codigo IATA)'
    )
    aeropuerto_origen = forms.CharField(
        max_length=3,
        min_length=3,
        widget=forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'Ej:MEX',
            'pattern':'[A-Z]{3}',
            'title':'Ingrese codigo IATA de 3 letras'
        }),
        label='Aerpuerto de Destino (Codigo IATA)'
    )
    def clean_aeropuerto_origen(self):
        codigo = self.cleaned_data['aeropuerto_origen'].upper()
        if not codigo.isalpha():
            raise forms.ValidationError('El  codigo debe contener solo letras.')
        return codigo
    def clean_aeropuerto_destino(self):
        codigo = self.cleaned_data['aeropuerto_destino'].upper()
        if not codigo.isalpha():
            raise forms.ValidationError('El  codigo debe contener solo letras.')
        return codigo