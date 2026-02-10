from pydantic import BaseModel, HttpUrl


class LabelImage(BaseModel):
    type: str
    uri: HttpUrl


class SubLabel(BaseModel):
    id: int
    name: str


class LabelResponse(BaseModel):
    id: int
    name: str
    profile: str | None = None
    urls: list[HttpUrl] = []
    images: list[LabelImage] = []
    sublabels: list[SubLabel] = []
