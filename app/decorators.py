from functools import wraps

from flask import abort, request
from flask_login import current_user, login_required

def wymagany_parametr(nazwa):
    def dekorator(widok):
        @wraps(widok)
        def opakowany(*args, **kwargs):
            if nazwa not in request.args:
                abort(400, description=f"Brak parametru {nazwa}")
            return widok(*args, **kwargs)
        return opakowany
    return dekorator

def rola_wymagana(*role):
    def dekorator(widok):
        @wraps(widok)
        def opakowany(*args, **kwargs):
            if not current_user.ma_role(*role):
                abort(403, description="Brak uprawnień do tej operacji")
            return widok(*args, **kwargs)

        return login_required(opakowany)

    return dekorator