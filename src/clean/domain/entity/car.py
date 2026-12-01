import pydantic


class Car(pydantic.BaseModel):
    doors: int
