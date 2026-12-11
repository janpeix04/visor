from sqlmodel import Field, SQLModel


class Season(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(nullable=False, max_length=50, unique=True)
