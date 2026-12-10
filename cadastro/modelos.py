from sqlmodel import Field, SQLModel
from pydantic import ConfigDict


class DadosTutor(SQLModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    nome: str = Field(min_length=1, max_length=100)


class Tutor(DadosTutor, table=True):
    id: int | None = Field(default=None, primary_key=True)


class DadosPet(SQLModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    nome: str = Field(min_length=1, max_length=100)
    especie: str = Field(min_length=1, max_length=60)
    tutor_id: int = Field(gt=0, foreign_key="tutor.id", index=True)


class Pet(DadosPet, table=True):
    id: int | None = Field(default=None, primary_key=True)
