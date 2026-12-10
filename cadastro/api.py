from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import FastAPI, HTTPException, Path
from fastapi.responses import RedirectResponse
from sqlmodel import SQLModel, select

from .banco import Banco, engine
from .modelos import DadosPet, DadosTutor, Pet, Tutor


@asynccontextmanager
async def iniciar(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield
    engine.dispose()


app = FastAPI(title="Cadastro Pet · Desenvolvimento Web II", lifespan=iniciar)
Identificador = Annotated[int, Path(gt=0)]


@app.get("/", include_in_schema=False)
def inicio():
    return RedirectResponse("/docs")


@app.get("/listartutores", tags=["Tutores"])
def listar_tutores(banco: Banco) -> list[Tutor]:
    return banco.exec(select(Tutor).order_by(Tutor.id)).all()


@app.get("/consultartutor/{id}", tags=["Tutores"])
def consultar_tutor(id: Identificador, banco: Banco) -> Tutor:
    tutor = banco.get(Tutor, id)
    if tutor is None:
        raise HTTPException(404, "Tutor não encontrado")
    return tutor


@app.post("/criartutor", status_code=201, tags=["Tutores"])
def criar_tutor(dados: DadosTutor, banco: Banco) -> Tutor:
    tutor = Tutor.model_validate(dados)
    banco.add(tutor)
    banco.commit()
    banco.refresh(tutor)
    return tutor


@app.get("/listarpets", tags=["Pets"])
def listar_pets(banco: Banco) -> list[Pet]:
    return banco.exec(select(Pet).order_by(Pet.id)).all()


@app.get("/consultarpet/{id}", tags=["Pets"])
def consultar_pet(id: Identificador, banco: Banco) -> Pet:
    pet = banco.get(Pet, id)
    if pet is None:
        raise HTTPException(404, "Pet não encontrado")
    return pet


@app.post("/criarpet", status_code=201, tags=["Pets"])
def criar_pet(dados: DadosPet, banco: Banco) -> Pet:
    if banco.get(Tutor, dados.tutor_id) is None:
        raise HTTPException(404, "Tutor não encontrado")
    pet = Pet.model_validate(dados)
    banco.add(pet)
    banco.commit()
    banco.refresh(pet)
    return pet
