from django import forms
from .models import Usuario

class UsuarioForm(forms.ModelForm):
    class Meta :
        model = Usuario 
        fields = ['first_name','last_name','email','age','password','phone']
        
        widgets = {
                'first_name' : forms.TextInput(attrs={'class':'form-control','placeholder':'Digite seu primeiro nome'}),
                'last_name' : forms.TextInput(attrs={'class':'form-control','placeholder':'Digite seu segundo nome'}),
                'email' : forms.EmailInput(attrs={'class':'form-control','placeholder':'Exemplo email@gmail.com'}),
                'age' : forms.NumberInput(attrs={'class':'form-control','min':0,'max':120}),
                'password' : forms.PasswordInput(attrs={'class':'form-control'}),
                'phone' : forms.TextInput(attrs={'class':'form-control','placeholder':'(xx)xxxxxxxxxx'})
            }
        
        labels = {
                'first_name': 'Primeiro nome',
                'last_name': 'sobrenome',
                'email': 'Email',
                'age': 'Idade',
                'password':'Senha',
                'Phone':'Telefone'
            }