from django import forms

class ContactoForm(forms.Form):
    nombre = forms.CharField(max_length=100, label="Tu Nombre")
    email = forms.EmailField(label="Correo Electrónico")
    asunto = forms.CharField(max_length=150, label="Asunto")
    contenido = forms.CharField(widget=forms.Textarea(attrs={'rows': 4}), label="Mensaje")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'
