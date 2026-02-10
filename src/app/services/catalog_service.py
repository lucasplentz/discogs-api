from fastapi import Depends

from app.clients.discogs_client import DiscogsClient, get_discogs_client


class CatalogService:
    def __init__(self, client: DiscogsClient) -> None:
        self.client = client

    async def search(self, q: str):
        return await self.client.search({"q": q})

    async def get_label_releases(
        self, label_id: int, page: int | None = None, per_page: int | None = None
    ):
        return await self.client.get_label_releases(label_id=label_id, page=page, per_page=per_page)

    async def get_label(
        self,
        label_id: int,
    ):
        return await self.client.get_label(label_id=label_id)

    async def get_artist_releases(
        self,
        artist_id: int,
        sort: str | None = None,
        sort_order: str | None = None,
    ):
        data = await self.client.get_artist_releases(
            artist_id=artist_id, sort=sort, sort_order=sort_order
        )

        pagination = data["pagination"]

        return {
            "pagination": {
                "page": pagination["page"],
                "pages": pagination["pages"],
                "per_page": pagination["per_page"],
                "total_items": pagination["items"],
            },
            "releases": [
                {
                    "id": r["id"],
                    "title": r["title"],
                    "year": r["year"],
                    "artist": r["artist"],
                    "format": r["artist"],
                }
                for r in data["releases"]
            ],
        }

    async def get_artist(
        self,
        artist_id: int,
    ):
        return await self.client.get_artist(artist_id=artist_id)

    async def get_master_versions_releases(
        self,
        master_id: int,
        page: int | None = None,
        per_page: int | None = None,
        format: str | None = None,
        label: str | None = None,
        released: str | None = None,
        country: str | None = None,
        sort: str | None = None,
        sort_order: str | None = None,
    ):
        return await self.client.get_master_versions_releases(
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

    async def get_master(
        self,
        master_id: int,
    ):
        return await self.client.get_master(
            master_id=master_id,
        )

    async def get_release_details(
        self,
        release_id: int,
        curr_abbr: str | None = None,
    ):
        return await self.client.get_release(
            release_id=release_id,
            curr_abbr=curr_abbr,
        )

    async def get_release_stats(
        self,
        release_id: int,
    ):
        release = await self.client.get_release(release_id)
        return release.get("community")


def get_catalog_service(
    client: DiscogsClient = Depends(get_discogs_client),
) -> CatalogService:
    return CatalogService(client)
