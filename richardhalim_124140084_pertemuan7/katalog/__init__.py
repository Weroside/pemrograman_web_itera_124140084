from pyramid.config import Configurator
from sqlalchemy.orm import sessionmaker

from .db import engine_database
from .views import SUMBER, katalog


def main(global_config, **settings):
    engine = settings.get("dbengine") or engine_database()
    with Configurator() as config:
        config.registry.sessions = sessionmaker(bind=engine)
        for sumber in SUMBER:
            dasar = "/api/v1/" + sumber
            config.add_route(sumber, dasar)
            config.add_route(sumber + ".detail", dasar + r"/{id:\d{1,10}}")
            for metode in ("GET", "POST"):
                config.add_view(katalog, route_name=sumber,
                                request_method=metode, renderer="json")
            for metode in ("GET", "PUT", "DELETE"):
                config.add_view(katalog, route_name=sumber + ".detail",
                                request_method=metode, renderer="json")
    return config.make_wsgi_app()
