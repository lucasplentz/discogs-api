from fastapi import APIRouter, Depends, HTTPException, Query

from app.api.schemas.artists import ArtistResponse
from app.api.schemas.artists_releases import ArtistReleaseResponse
from app.api.schemas.enums import Currency, Sort
from app.api.schemas.labels import LabelResponse
from app.api.schemas.labels_releases import LabelReleaseResponse
from app.api.schemas.masters import MasterResponse
from app.api.schemas.masters_versions import MasterVersionsResponse
from app.api.schemas.releases import ComunityStats, ReleaseResponse
from app.services.catalog_service import CatalogService, get_catalog_service

router = APIRouter(prefix="/catalog", tags=["catalog"])


# Issue a search query to our database. This endpoint accepts pagination parameters
@router.get("/search")
async def search(
    q: str = Query(..., min_length=1), service: CatalogService = Depends(get_catalog_service)
):
    return await service.search(q)


# Returns a list of Releases associated with the label. Accepts Pagination parameters.
@router.get("/labels/{label_id}/releases", response_model=LabelReleaseResponse)
async def label_releases(
    label_id: int,
    page: int | None = Query(default=1, ge=1),
    per_page: int | None = Query(default=50, ge=1, le=100),
    service: CatalogService = Depends(get_catalog_service),
):
    return await service.get_label_releases(
        label_id=label_id,
        page=page,
        per_page=per_page,
    )


# The Label resource represents a label, company, recording studio, location, or
# other entity involved with Artists and Releases. Labels were recently
# expanded in scope to include things that aren’t labels – the name is an artifact of this history.
@router.get("/labels/{label_id}", response_model=LabelResponse)
async def label(label_id: int, service: CatalogService = Depends(get_catalog_service)):
    return await service.get_label(label_id=label_id)


# Returns a list of Releases and Masters associated with the Artist.
# Accepts Pagination.
@router.get("/artists/{artist_id}/releases", response_model=ArtistReleaseResponse)
async def artist_releases(
    artist_id: int,
    sort: str | None = Query(
        default="year", description="Sort items by this field: 'year', 'title', 'format'"
    ),
    sort_order: str | None = Query(
        default="desc", description="Sort items in a particular order (ones of 'asc', 'desc')"
    ),
    service: CatalogService = Depends(get_catalog_service),
):
    return await service.get_artist_releases(
        artist_id=artist_id,
        sort=sort,
        sort_order=sort_order,
    )


# The Artist resource represents a person in the Discogs database
# who contributed to a Release in some capacity.
@router.get("/artists/{artist_id}", response_model=ArtistResponse)
async def artist(
    artist_id: int,
    service: CatalogService = Depends(get_catalog_service),
):
    return await service.get_artist(
        artist_id=artist_id,
    )


# Retrieves a list of all Releases that are versions of this master.
# Accepts Pagination parameters.
@router.get("/masters/{master_id}/versions", response_model=MasterVersionsResponse)
async def master_versions_releases(
    master_id: int,
    page: int | None = Query(default=1, ge=1),
    per_page: int | None = Query(default=25, ge=0),
    format: str | None = Query(default=None),
    label: str | None = Query(default=None, max_length=50),
    released: str | None = Query(default=None, max_length=4, format="YYYY"),
    country: str | None = Query(default=None),
    sort: Sort | None = Query(default=Sort.released),
    sort_order: str | None = Query(
        default="desc", description="Sort items in a particular order (ones of 'asc', 'desc')"
    ),
    service: CatalogService = Depends(get_catalog_service),
):
    return await service.get_master_versions_releases(
        master_id=master_id,
        page=page,
        per_page=per_page,
        format=format,
        label=label,
        released=released,
        country=country,
        sort=sort,
        sort_order=sort_order,
    )


# The Master resource represents a set of similar Releases. Masters (also known as “master releases”)
# have a “main release” which is often the chronologically earliest.
@router.get("/masters/{master_id}", response_model=MasterResponse)
# @router.get("/masters/{master_id}")
async def master(master_id: int, service: CatalogService = Depends(get_catalog_service)):
    return await service.get_master(
        master_id=master_id,
    )


# The Release Stats endpoint retrieves the total number of “haves” (in the community’s collections)
# and “wants” (in the community’s wantlists) for a given release.
@router.get("/releases/{release_id}/stats", response_model=ComunityStats)
async def release_stats(release_id: int, service: CatalogService = Depends(get_catalog_service)):
    community = await service.get_release_stats(release_id=release_id)

    if community is None:
        raise HTTPException(404, detail="Community stats not available")
    return community


# The Release resource represents a particular physical or digital object released by one or more Artists.
@router.get("/releases/{release_id}", response_model=ReleaseResponse)
#@router.get("/releases/{release_id}")
async def release_details(
    release_id: int,
    curr_abbr: Currency | None = Query(default=Currency.USD),
    service: CatalogService = Depends(get_catalog_service),
):
    return await service.get_release_details(
        release_id=release_id,
        curr_abbr=curr_abbr,
    )
