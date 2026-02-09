from wtforms import Form, StringField
from wtforms import SearchField,IntegerField,PasswordField,FloatField, RadioField
from wtforms import EmailField
from wtforms import validators

class UserForm(Form):
    matricula=IntegerField("Matricula",[
        validators.DataRequired(message="El campo es requerido"),
        validators.NumberRange(min=100, max=1000, message="Ingrese valor valido")
    ])
    nombre=StringField("Nombre",[
        validators.DataRequired(message="El campo es requerido"),
        validators.length(min=3,max=10,message="Ingresa nombre valido")
    ])
    apaterno=StringField("Apaterno",[
        validators.DataRequired(message="El campo es requerido")
    ])
    amaterno=StringField("Amaterno",[
        validators.DataRequired(message="El campo es requerido")
    ])
    correo=EmailField("Correo",[
        validators.Email(message="Ingresa correo valido")
    ])

class CinepolisForm(Form):
    nombre=StringField("Nombre",[
                       validators.DataRequired(message="El campo es requerido")])
    cantidadCompradores=IntegerField("cantidadCompradores",[
                                     validators.DataRequired(message="El campo es requerido"),
                                     validators.number_range(min=1,message="Minimo un comprador")])
    tarjetaCinepolis=RadioField('¿Cuenta con tarjeta Cinépolis?',
                                [validators.DataRequired(message="El campo es requrido")],
        choices=[
            ('true', 'Sí'),
            ('false', 'No')
        ]
        )
    boletos=IntegerField("Boletos",[
                         validators.DataRequired(message="Campo requerido"),
                         validators.number_range(min=1,message="minimo un boleto")])