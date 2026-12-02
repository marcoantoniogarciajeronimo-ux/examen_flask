from flask import Flask, render_template, request

app = Flask(__name__)

# ==============================================
# BANCO DE PREGUNTAS
# ==============================================
preguntas = [
    # ======================
    # 15 PREGUNTAS a,b,c,d
    # ======================
    {
        "id": 1,
        "tipo": "opcion",
        "pregunta": "¿Qué lenguaje de programación usamos con Flask?",
        "opciones": ["Java", "Python", "C++", "PHP"],
        "respuesta": "b"
    },
    {
        "id": 2,
        "tipo": "opcion",
        "pregunta": "¿Qué significa HTML?",
        "opciones": ["Hyper Text Markup Language", "High Tech Modern Language", "Home Tool Markup Language", "Hyperlinks and Text Markup Language"],
        "respuesta": "a"
    },
    {
        "id": 3,
        "tipo": "opcion",
        "pregunta": "¿Con qué palabra se define una función en Python?",
        "opciones": ["func", "def", "function", "define"],
        "respuesta": "b"
    },
    {
        "id": 4,
        "tipo": "opcion",
        "pregunta": "¿Cuál es el archivo donde van las páginas web en Flask?",
        "opciones": ["estilo.css", "app.py", "index.html", "base_datos.sql"],
        "respuesta": "c"
    },
    {
        "id": 5,
        "tipo": "opcion",
        "pregunta": "¿Qué carpeta contiene los archivos HTML en Flask?",
        "opciones": ["estaticos", "archivos", "templates", "paginas"],
        "respuesta": "c"
    },
    {
        "id": 6,
        "tipo": "opcion",
        "pregunta": "¿Qué método HTTP se usa para enviar datos de un formulario?",
        "opciones": ["GET", "POST", "SEND", "PUT"],
        "respuesta": "b"
    },
    {
        "id": 7,
        "tipo": "opcion",
        "pregunta": "¿Qué símbolo se usa para crear una lista en Python?",
        "opciones": ["( )", "{ }", "[ ]", "< >"],
        "respuesta": "c"
    },
    {
        "id": 8,
        "tipo": "opcion",
        "pregunta": "¿Cuál de estos es un tipo de dato entero?",
        "opciones": ["'5'", "3.14", "10", "True"],
        "respuesta": "c"
    },
    {
        "id": 9,
        "tipo": "opcion",
        "pregunta": "¿Qué estructura usamos para tomar decisiones en Python?",
        "opciones": ["for", "while", "if", "def"],
        "respuesta": "c"
    },
    {
        "id": 10,
        "tipo": "opcion",
        "pregunta": "¿Cuál es el operador de igualdad?",
        "opciones": ["=", "==", "===", ":="],
        "respuesta": "b"
    },
    {
        "id": 11,
        "tipo": "opcion",
        "pregunta": "¿Qué nos permite usar variables dentro de HTML en Flask?",
        "opciones": ["CSS", "Jinja2", "JavaScript", "PHP"],
        "respuesta": "b"
    },
    {
        "id": 12,
        "tipo": "opcion",
        "pregunta": "¿Qué extensión tienen los archivos de Python?",
        "opciones": [".pyt", ".py", ".python", ".pn"],
        "respuesta": "b"
    },
    {
        "id": 13,
        "tipo": "opcion",
        "pregunta": "¿Cuál de estos es un ciclo que se repite un número definido de veces?",
        "opciones": ["while", "if", "for", "def"],
        "respuesta": "c"
    },
    {
        "id": 14,
        "tipo": "opcion",
        "pregunta": "¿Qué hace la función print()?",
        "opciones": ["Guarda datos", "Muestra información en pantalla", "Pide datos al usuario", "Cierra el programa"],
        "respuesta": "b"
    },
    {
        "id": 15,
        "tipo": "opcion",
        "pregunta": "¿Cuál es el framework web que estamos utilizando?",
        "opciones": ["Django", "Flask", "Laravel", "React"],
        "respuesta": "b"
    },
    
    # ======================
    # 5 PREGUNTAS VERDADERO/FALSO
    # ======================
    {
        "id": 16,
        "tipo": "vf",
        "pregunta": "Python es un lenguaje de programación.",
        "respuesta": "Verdadero"
    },
    {
        "id": 17,
        "tipo": "vf",
        "pregunta": "En Python, las tuplas se pueden modificar después de crearlas.",
        "respuesta": "Falso"
    },
    {
        "id": 18,
        "tipo": "vf",
        "pregunta": "Flask es un microframework escrito en Python.",
        "respuesta": "Verdadero"
    },
    {
        "id": 19,
        "tipo": "vf",
        "pregunta": "El método GET envía los datos de forma visible en la dirección web.",
        "respuesta": "Verdadero"
    },
    {
        "id": 20,
        "tipo": "vf",
        "pregunta": "Un comentario en Python empieza con el símbolo $",
        "respuesta": "Falso"
    },
    
    # ======================
    # 5 PREGUNTAS PARA COMPLETAR
    # ======================
    {
        "id": 21,
        "tipo": "completar",
        "pregunta": "Para iniciar una aplicación Flask debemos importar la clase ______ usando: from flask import Flask",
        "respuesta": "Flask"
    },
    {
        "id": 22,
        "tipo": "completar",
        "pregunta": "El método que se usa para devolver una página HTML se llama ______ template.",
        "respuesta": "render"
    },
    {
        "id": 23,
        "tipo": "completar",
        "pregunta": "Una variable que solo puede tomar los valores True o False se llama ______.",
        "respuesta": "booleano"
    },
    {
        "id": 24,
        "tipo": "completar",
        "pregunta": "Para crear una ruta en Flask usamos el decorador @app.route('/______')",
        "respuesta": "/"
    },
    {
        "id": 25,
        "tipo": "completar",
        "pregunta": "Un bloque de código que realiza una tarea específica y se puede reutilizar se llama ______.",
        "respuesta": "función"
    }
]

# ==============================================
# RUTAS
# ==============================================
@app.route('/')
def index():
    return render_template('index.html', preguntas=preguntas)

@app.route('/resultado', methods=['POST'])
def resultado():
    aciertos = 0
    total = len(preguntas)
    
    for p in preguntas:
        clave = f"p{p['id']}"
        resp_usuario = request.form.get(clave, "").strip()
        
        if resp_usuario == p['respuesta']:
            aciertos += 1
    
    calificacion = round((aciertos / total) * 10, 2)
    aprobado = aciertos >= 15  # ≥15 aciertos = Aprobado
    
    return render_template('resultado.html',
                           aciertos=aciertos,
                           total=total,
                           calificacion=calificacion,
                           aprobado=aprobado)

import os
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
