from flask import Flask, render_template, request
from flask import flash
from flask_wtf.csrf import CSRFProtect

import forms

app = Flask(__name__)
app.secret_key='clave seccreta'

csrf=CSRFProtect()

@app.route("/")
def index(): 
    titulo="Flask IDGS801"
    lista=["Juan","Mario","Pedro","Dario"]
    return render_template("index.html",titulo=titulo, lista=lista)

@app.route("/operaBas",methods=['GET','POST'])
def operas1():
    n1=0
    n2=0
    res=0
    if request.method=='POST':
        n1=request.form.get('n1')
        n2=request.form.get('n2')
        res=float(n1)+float(n2)
    return render_template("operasBas.html",n1=n1,n2=n2,res=res)

@app.route("/resultado",methods=['GET','POST'])
def resultado():
    n1=request.form.get('n1')
    n2=request.form.get('n2')
    tem=float(n1)+float(n2)
    return f"La suma es: {tem}"

@app.route("/alumnos")
def hola():
    return render_template("alumnos.html")

@app.route("/usuarios",methods=['GET','POST'])
def user():
    mat=0
    nom=''
    apa=''
    ama=''
    email=''
    usuario_class=forms.UserForm(request.form)
    if request.method=='POST' and usuario_class.validate():
        mat=usuario_class.matricula.data
        nom=usuario_class.nombre.data
        apa=usuario_class.apaterno.data
        ama=usuario_class.amaterno.data
        email=usuario_class.correo.data
        mensaje='Bienvenido {}'.format(nom)
        flash(mensaje)

    return render_template("usuarios.html", form=usuario_class,
                           mat=mat,nom=nom,apa=apa,ama=ama,email=email)

@app.route("/numero/<int:n>")
def numero(n):
    return f"<h1>El numero es: {n}</h1"

@app.route("/user/<int:id>/<string:username>")
def username(id, username):
    return f"<h1>!Hola, {username}! Tu ID es: {id}"

@app.route("/suma/<float:n1>/<float:n2>")
def suma(n1,n2):
    return f"<h1>La suma es: {n1+n2}</h1>"

@app.route("/default/")
@app.route("/default/<string:parm>")
def func(parm="juan"):
    return f"<h1>Hola, {parm}!</h1>"

@app.route("/operas")
def operas():
    return '''
<form>
<label for="name">Name:</label>
<input type="text" id="name" name="name" requiered>
</br>
<label for="name">apepaterno:</label>
<input type"=text" id="name name="name" requiered>
</form> 
'''

if __name__ == "__main__":
    csrf.init_app(app)
    app.run(debug=True)