from pydantic import BaseModel, Field


class Pagination(BaseModel):
    page: int
    pages: int
    per_page: int
    items: int


class VersionCommunityStats(BaseModel):
    in_wantlist: int
    in_collection: int


class VersionStats(BaseModel):
    community: VersionCommunityStats


class MasterVersion(BaseModel):
    id: int
    title: str
    label: str | None = None
    country: str | None = None
    released: str | None = None
    format: str | None = None
    major_formats: list[str] = Field(default_factory=list)
    catno: str | None = None
    thumb: str | None = None
    resource_url: str | None = None
    status: str | None = None
    stats: VersionStats | None = None


class MasterVersionsResponse(BaseModel):
    pagination: Pagination
    versions: list[MasterVersion] = Field(default_factory=list)
