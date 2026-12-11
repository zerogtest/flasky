from flask import Blueprint

main = Blueprint('main', __name__)

from . import views, errors  # noqa: F401
from ..models import Permission


@main.app_context_processor
def inject_permissions():
    return dict(Permission=Permission)
