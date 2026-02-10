from pydantic import BaseModel


class ArtistReleaseItem(BaseModel):
    id: int
    title: str
    year: int | None = None
    artist: str | None = None
    format: str | None = None


class Pagination(BaseModel):
    page: int
    pages: int
    per_page: int
    total_items: int


class ArtistReleaseResponse(BaseModel):
    pagination: Pagination
    releases: list[ArtistReleaseItem]
