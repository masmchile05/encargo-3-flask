# Importo Flask y las funciones necesarias
from flask import Flask, render_template, request

# Creo la aplicación Flask
app = Flask(__name__)


# Ruta principal
# Esta será la primera página que verá el usuario
@app.route("/")
def index():
    return render_template("index.html")


# Ruta del ejercicio 1
# Aquí utilizo GET para mostrar el formulario
# y POST para recibir los datos enviados
@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():

    # Variables donde guardaré los resultados
    promedio = None
    estado = None
    error = None

    # Verifico si el usuario presionó el botón enviar
    if request.method == "POST":

        try:
            # Obtengo los datos escritos en el formulario
            nota1 = float(request.form["nota1"])
            nota2 = float(request.form["nota2"])
            nota3 = float(request.form["nota3"])
            asistencia = float(request.form["asistencia"])

            # Valido que las notas estén entre 10 y 70
            if not (10 <= nota1 <= 70 and
                    10 <= nota2 <= 70 and
                    10 <= nota3 <= 70):

                error = "Las notas deben estar entre 10 y 70."

            # Valido que la asistencia esté entre 0 y 100
            elif not (0 <= asistencia <= 100):

                error = "La asistencia debe estar entre 0 y 100."

            else:
                # Calculo el promedio de las 3 notas
                promedio = round((nota1 + nota2 + nota3) / 3, 1)

                # Verifico si cumple las condiciones de aprobación
                # Debe tener promedio mayor o igual a 40
                # y asistencia mayor o igual a 75
                if promedio >= 40 and asistencia >= 75:
                    estado = "APROBADO"
                else:
                    estado = "REPROBADO"

        # Si el usuario escribe algo incorrecto
        # muestro un mensaje de error
        except ValueError:
            error = "Debe ingresar solo números válidos."

    # Retorno la página junto con los resultados
    return render_template(
        "ejercicio1.html",
        promedio=promedio,
        estado=estado,
        error=error
    )


# Ruta del ejercicio 2
@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():

    # Variables para guardar el resultado
    nombre_mayor = None
    cantidad = None
    error = None

    # Verifico si el formulario fue enviado
    if request.method == "POST":

        # Obtengo los nombres ingresados
        nombre1 = request.form["nombre1"].strip()
        nombre2 = request.form["nombre2"].strip()
        nombre3 = request.form["nombre3"].strip()

        # Verifico que los campos no estén vacíos
        if nombre1 == "" or nombre2 == "" or nombre3 == "":
            error = "Debe ingresar los tres nombres."

        else:
            # Guardo los nombres en una lista
            nombres = [nombre1, nombre2, nombre3]

            # Utilizo max() y len() para obtener
            # el nombre con mayor cantidad de caracteres
            nombre_mayor = max(nombres, key=len)

            # Obtengo la cantidad de letras
            cantidad = len(nombre_mayor)

    # Retorno la página con el resultado
    return render_template(
        "ejercicio2.html",
        nombre_mayor=nombre_mayor,
        cantidad=cantidad,
        error=error
    )


# Inicio la aplicación Flask
if __name__ == "__main__":
    app.run(debug=True)