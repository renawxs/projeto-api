from flask import Flask

app = Flask(__name__)

@app.route('/')
def inicio():
    return 'Minha primeira API está funcionando!'

@app.route('/soma/<int:a>/<int:b>')
def soma(a, b):
    resultado = a + b
    return f'{a} + {b} = {resultado}'

if __name__ == '__main__':
    app.run(debug=True)