from main import app

# rotas

@app.route("/")
def homepage():
        return "<p>Homepage</p>"
@app.route("/jpeg")
def jpegpage():
        return "<p>Pagina para o Jpeg</p>"

@app.route("/mp3")
def mp3page():
        return "<p>Pagina para o MP3</p>"
