from flask import Flask, render_template, jsonify, request
import random

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    quotes = "Appuyez sur le bouton pour générer une citation"
    if request.method == "POST" : 
        quotes = random.choice(quotes_list)
    return render_template('index.html', quotes=quotes)

quotes_list= [

"Le courage n'est pas l'absence de peur, mais la capacité de vaincre ce qui fait peur.",
"La beauté est dans les yeux de celui qui regarde.",
"Fais de ta vie un rêve, et d'un rêve, une réalité.",
"Le souvenir, c'est la présence invisible.",
"Vis comme si tu devais mourir demain.",
"Un seul être vous manque et tout est dépeuplé ",
"La vie est un mystère qu'il faut vivre, et non un problème à résoudre ",
"La vie, c'est comme une bicyclette, il faut avancer pour ne pas perdre l'équilibre.",
"Choisissez un travail que vous aimez et vous n'aurez pas à travailler un seul jour de votre vie.",
"Offrir l'amitié à qui veut l'amour, c'est donner du pain à qui meurt de soif",
"A pisser contre le vent, on mouille sa chemise",
"Le fou semble sage quand il se tait",
"Il ne faut pas mettre la charrue avant les boeufs",
"Quelque brave qu’on soit on n’est guère sans crainte.",
"  L'intelligence consiste à ne pas faire deux fois la même erreur.",
"Science sans conscience n'est que ruine de l'âme.",
"À l'état de nature, l'homme est un loup pour l'homme.",
"Je suis comme un milieu entre dieu et le néant.",
"Petit poisson deviendra grand pourvu que Dieu lui prête vie.",



]

app.run(debug=False, port=5050)