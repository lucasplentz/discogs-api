from pydantic import BaseModel


## Labels releases
class LabelCommunityStats(BaseModel):
    in_wantlist: int
    in_collection: int


class LabelReleaseStats(BaseModel):
    community: LabelCommunityStats


class LabelRelease(BaseModel):
    id: int
    title: str
    year: int | None = None
    artist: str | None = None
    format: str | None = None
    catno: str | None = None
    thumb: str | None = None
    resource_url: str | None = None
    stats: LabelReleaseStats | None = None


class LabelReleaseResponse(BaseModel):
    releases: list[LabelRelease] = []
