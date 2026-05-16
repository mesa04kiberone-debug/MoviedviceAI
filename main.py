from flask import Flask, render_template, request
from transformers import pipeline
import random

app = Flask(__name__)

sentiment_analyzer = pipeline(
    "sentiment-analysis",
    model="blanchefort/rubert-base-cased-sentiment"
)

# Diccionario de películas por estado de ánimo
peliculas = {
    "positivo": [
        ("La La Land", "una historia alegre y musical que te llenará de energía"),
        ("Intocable", "una amistad inspiradora que te hará reír y emocionarte"),
        ("Up", "una aventura divertida y conmovedora sobre seguir tus sueños"),
        ("El rey león", "una épica historia de superación y esperanza"),
        ("Forrest Gump", "un viaje inspirador a través de la vida"),
        ("Coco", "una celebración colorida de la familia y la música"),
        ("Paddington 2", "pura alegría y bondad en cada escena")
    ],
    "negativo": [
        ("Intocable", "te levantará el ánimo con su humor y calidez"),
        ("El viaje de Chihiro", "una historia mágica que te hará olvidar tus problemas"),
        ("Cadena de favores", "restaurará tu fe en la humanidad"),
        ("Buscando a Nemo", "una aventura tierna que te sacará una sonrisa"),
        ("El pianista", "una historia de esperanza en tiempos difíciles"),
        ("La vida es bella", "el amor y la imaginación pueden con todo"),
        ("Soul", "te hará reflexionar sobre el verdadero sentido de la vida")
    ],
    "neutro": [
        ("Inception", "una mente maestra que te mantendrá intrigado"),
        ("Interestelar", "una aventura espacial que te hará soñar"),
        ("El gran truco", "llena de misterio y giros inesperados"),
        ("Matrix", "una historia filosófica que te hará pensar"),
        ("Parásitos", "un thriller inteligente y sorprendente"),
        ("Whiplash", "intensa y adictiva, te mantendrá al borde del asiento")
    ]
}


def get_movie_recommendation(mood):
    """Recomienda una película aleatoria según el estado de ánimo"""
    movies = peliculas.get(mood, peliculas["neutro"])
    movie, reason = random.choice(movies)
    return f"te recomiendo que mires '{movie}' porque {reason}."


@app.route("/", methods=["GET", "POST"])
def index():
    recommendation = ""
    user_text = ""

    if request.method == "POST":
        user_text = request.form["message"]

        try:
            result = sentiment_analyzer(user_text)[0]
            label = result["label"]

            if label == "POSITIVE":
                mood = "POSITIVO"
                mood_lower = "positivo"
            elif label == "NEGATIVE":
                mood = "NEGATIVO"
                mood_lower = "negativo"
            else:
                mood = "NEUTRO"
                mood_lower = "neutro"

            ai_text = get_movie_recommendation(mood_lower)
            recommendation = f"Humor: {mood}. Recomendación: {ai_text}"

        except Exception as e:
            recommendation = f"Error al analizar: {str(e)}"

    return render_template("index.html", recommendation=recommendation, user_text=user_text)


if __name__ == "__main__":
    app.run(debug=True)