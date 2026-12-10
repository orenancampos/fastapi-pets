import os
from typing import Annotated

from fastapi import Depends
from sqlalchemy import event
from sqlalchemy.engine import make_url
from sqlmodel import Session, create_engine

url = make_url(os.getenv("DATABASE_URL", "sqlite:///cadastro.db"))
if url.drivername in {"postgres", "postgresql"}:
    url = url.set(drivername="postgresql+psycopg")

engine = create_engine(url, pool_pre_ping=True)

if url.get_backend_name() == "sqlite":
    @event.listens_for(engine, "connect")
    def habilitar_chaves_estrangeiras(conexao, _registro):
        conexao.execute("PRAGMA foreign_keys=ON")


def abrir_sessao():
    with Session(engine) as sessao:
        yield sessao


Banco = Annotated[Session, Depends(abrir_sessao)]
