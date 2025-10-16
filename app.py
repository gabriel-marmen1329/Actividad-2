from flask import Flask, render_template, request, redirect, url_for, flash
from library import Library
from models import Book, Member

app = Flask(__name__)
app.secret_key = "dev-key"

lib = Library()

def seed_if_empty():
    if not lib.books and not lib.members:
        lib.add_book("Bajo la misma estrella", "Andres Manuel Lopez Obrador", 2010)
        lib.add_book("Mein Kampf", "Adolfo Hitler", 1940)
        lib.add_book("Meridiano de sangre", "Cormac McCarthy", 1960)
        lib.add_book("Cañitas", "Carlos trejo", 2000)

        lib.add_member("Ana sofia")
        lib.add_member("Juan Gabriel")
        lib.add_member("Gabriel")
        lib.add_member("Juan Gabriel")

        @app.route("/")#creacion de rutas
        def index():
            seed_if_empty()
            totals = {
                "books": len(lib.books),
                "members": len(lib.members),
                "available": len(lib.list_available())
            }
            return render_template("index.html", totals=totals) 
        

        if __name__ == "__main__":
            app.run(debug=True)

        