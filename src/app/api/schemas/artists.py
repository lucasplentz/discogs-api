from pydantic import BaseModel, HttpUrl


class ArtistAliases(BaseModel):
    id: int
    name: str


class ArtistResponse(BaseModel):
    name: str
    id: int
    realname: str | None = None
    profile: str | None = None
    urls: list[HttpUrl] = []
    namevariations: list[str] = []
    aliases: list[ArtistAliases] = []
