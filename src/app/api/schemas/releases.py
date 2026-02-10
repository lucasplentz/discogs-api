from pydantic import BaseModel, Field, HttpUrl

from app.api.schemas.masters import MasterArtists


## releases stats
class Rating(BaseModel):
    count: int
    average: float


class ComunityStats(BaseModel):
    have: int
    want: int
    rating: Rating


class ReleaseLabels(BaseModel):
    name: str
    catno: str
    entity_type: str
    entity_type_name: str
    id: int

class ReleaseSeries(ReleaseLabels):
    pass

class ReleaseCompanies(ReleaseLabels):
    pass


class ReleaseFormats(BaseModel):
    name: str
    qty: str
    descriptions: list[str]


class ReleaseResponse(BaseModel):
    id: int
    year: int
    uri: HttpUrl
    artists: list[MasterArtists] = Field(default_factory=list)
    artists_sort: str
    labels: list[ReleaseLabels] = Field(default_factory=list)
    series: list[ReleaseSeries] = Field(default_factory=list)
    companies: list[ReleaseCompanies] = Field(default_factory=list)
    formats: list[ReleaseFormats] = Field(default_factory=list)
    community: ComunityStats
