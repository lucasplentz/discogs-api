from pydantic import BaseModel, Field, HttpUrl


class MasterStyles(BaseModel):
    styles: str


class MasterTrackList(BaseModel):
    position: str
    type_: str
    title: str
    duration: str


class MasterArtists(BaseModel):
    name: str
    id: int


class MasterResponse(BaseModel):
    id: int
    main_release: int
    most_recent_release: int
    uri: HttpUrl
    num_for_sale: int
    lowest_price: float
    genres: list[str] = []
    styles: list[MasterStyles] = []
    year: int
    tracklist: list[MasterTrackList] = Field(default_factory=list)
    artists: list[MasterArtists] = Field(default_factory=list)
    title: str
