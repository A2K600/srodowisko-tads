import click

from .services import wczytaj_zbior
from .extensions import db
from .models import Uzytkownik

MIN_DLUGOSC_HASLA = 12

def zarejestruj_polecenia(app):
    @app.cli.command("load-orders")
    def load_orders():
        with open(app.config["SCIEZKA_DANYCH"], "rb") as plik:
            liczba = wczytaj_zbior(plik)
        click.echo(f"Wczytano {liczba} zamówień")
    @app.cli.command("create-user")
    @click.argument("login")
    @click.option("--role", type=click.Choice(["czytelnik", "analityk", "kierownik"]), default="analityk")
    @click.password_option()
    def create_user(login, role, password):
        if len(password) < MIN_DLUGOSC_HASLA:
            raise click.ClickException(f"Hasło musi mieć co najmniej {MIN_DLUGOSC_HASLA} znaków")
        if db.session.scalar(db.select(Uzytkownik).where(Uzytkownik.login == login)):
            raise click.ClickException(f"Konto {login} już istnieje")
        konto = Uzytkownik(login=login, rola=role)
        konto.ustaw_haslo(password)
        db.session.add(konto)
        db.session.commit()
        click.echo(f"Utworzono konto {login} ({role})")