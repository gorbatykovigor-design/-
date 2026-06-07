from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    content = ""

    if request.method == 'POST':
        file = request.files['file']

        if file:
            content = file.read().decode('utf-8')

    return render_template('index.html', content=content)

if __name__ == '__main__':
    app.run(debug=True)