"""
Client for fetching D&D 5e SRD data from dnd5eapi.co.

All API access is centralized here so that if the API base URL, paths,
or response shape change, we only update this module.

Usage:
    from app.config import get_settings
    from app.dnd_client import DndApiClient

    settings = get_settings()
    client = DndApiClient(base_url=settings.DND_API_BASE)
    root = await client.get_api_root()
    classes = await client.get_list("classes")
    fighter = await client.get_detail("classes", "fighter")
    all_classes = await client.get_all("classes")  # list of { index, name, data }
"""
import logging
from typing import Any

import httpx

from app.config import get_settings

logger = logging.getLogger(__name__)

# If the API root format changes, we can still iterate these keys.
# Path segment is used as-is (e.g. "ability-scores", "damage-types").
DEFAULT_RESOURCE_KEYS = [
    "ability-scores",
    "alignments",
    "backgrounds",
    "classes",
    "conditions",
    "damage-types",
    "equipment",
    "equipment-categories",
    "feats",
    "features",
    "languages",
    "magic-items",
    "magic-schools",
    "monsters",
    "proficiencies",
    "races",
    "rule-sections",
    "rules",
    "skills",
    "spells",
    "subclasses",
    "subraces",
    "traits",
    "weapon-properties",
]


class DndApiError(Exception):
    """Raised when the D&D API returns an error or unexpected response."""

    def __init__(self, message: str, status_code: int | None = None, resource: str | None = None):
        super().__init__(message)
        self.status_code = status_code
        self.resource = resource


class DndApiClient:
    """
    Async client for dnd5eapi.co. Base URL is configurable (e.g. via DND_API_BASE).
    """

    def __init__(self, base_url: str | None = None, timeout: float = 30.0):
        self.base_url = (base_url or get_settings().DND_API_BASE).rstrip("/")
        self.timeout = timeout

    def _url(self, path: str) -> str:
        """Build full URL. Path should start with / or be a segment like 'classes'."""
        path = path.lstrip("/")
        return f"{self.base_url}/{path}"

    async def get_api_root(self) -> dict[str, str]:
        """
        Fetch the API root (manifest). Returns dict of resource key -> path,
        e.g. {"classes": "/api/2014/classes", "races": "/api/2014/races"}.

        If the API root format changes, we fall back to DEFAULT_RESOURCE_KEYS
        and build paths as base_url + "/" + key.
        """
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            try:
                r = await client.get(self.base_url)
                r.raise_for_status()
                data = r.json()
            except httpx.HTTPStatusError as e:
                raise DndApiError(
                    f"API root failed: {e.response.status_code}",
                    status_code=e.response.status_code,
                    resource="root",
                ) from e
            except httpx.RequestError as e:
                raise DndApiError(f"Request failed: {e}", resource="root") from e

        if not isinstance(data, dict):
            logger.warning("API root did not return a dict; using DEFAULT_RESOURCE_KEYS")
            return {key: f"/{key}" for key in DEFAULT_RESOURCE_KEYS}

        # API returns keys like "ability-scores", "classes"; values like "/api/2014/classes".
        # We only need the keys for get_list/get_detail (we build URL from base_url + "/" + key).
        return {k: v if isinstance(v, str) else f"/{k}" for k, v in data.items()}

    async def get_list(self, resource_key: str) -> list[dict[str, Any]]:
        """
        Fetch list of items for a resource. Returns list of { "index", "name", "url" }
        (and any other keys the API returns per item).

        API response shape: { "count": N, "results": [ { "index", "name", "url" }, ... ] }
        """
        url = self._url(resource_key)
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            try:
                r = await client.get(url)
                r.raise_for_status()
                data = r.json()
            except httpx.HTTPStatusError as e:
                raise DndApiError(
                    f"List failed for {resource_key}: {e.response.status_code}",
                    status_code=e.response.status_code,
                    resource=resource_key,
                ) from e
            except httpx.RequestError as e:
                raise DndApiError(f"Request failed for {resource_key}: {e}", resource=resource_key) from e

        if not isinstance(data, dict):
            raise DndApiError(f"Unexpected response type for {resource_key}", resource=resource_key)

        results = data.get("results")
        if not isinstance(results, list):
            return []
        return results

    async def get_json(self, path: str) -> dict[str, Any]:
        """
        Fetch JSON from a path relative to base_url (e.g. 'classes/wizard/spells').
        Used for class spell lists and other nested endpoints.
        """
        path = path.lstrip("/")
        url = self._url(path)
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            try:
                r = await client.get(url)
                r.raise_for_status()
                return r.json()
            except httpx.HTTPStatusError as e:
                raise DndApiError(
                    f"Request failed for {path}: {e.response.status_code}",
                    status_code=e.response.status_code,
                    resource=path,
                ) from e
            except httpx.RequestError as e:
                raise DndApiError(f"Request failed for {path}: {e}", resource=path) from e

    async def get_detail(self, resource_key: str, index: str) -> dict[str, Any]:
        """
        Fetch a single resource by index. Returns the full JSON object (e.g. class,
        race, monster) as returned by the API. If the API adds or removes fields,
        we store whatever is returned (no schema enforced here).
        """
        url = self._url(f"{resource_key}/{index}")
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            try:
                r = await client.get(url)
                r.raise_for_status()
                return r.json()
            except httpx.HTTPStatusError as e:
                if e.response.status_code == 404:
                    raise DndApiError(
                        f"Not found: {resource_key}/{index}",
                        status_code=404,
                        resource=resource_key,
                    ) from e
                raise DndApiError(
                    f"Detail failed for {resource_key}/{index}: {e.response.status_code}",
                    status_code=e.response.status_code,
                    resource=resource_key,
                ) from e
            except httpx.RequestError as e:
                raise DndApiError(
                    f"Request failed for {resource_key}/{index}: {e}",
                    resource=resource_key,
                ) from e

    async def get_all(
        self,
        resource_key: str,
        *,
        skip_missing: bool = True,
    ) -> list[dict[str, Any]]:
        """
        Fetch list then detail for each item. Returns list of
        { "index": str, "name": str, "data": dict } suitable for DB upsert.

        If skip_missing is True, 404s on detail are skipped and logged; otherwise
        they raise DndApiError.
        """
        items = await self.get_list(resource_key)
        out: list[dict[str, Any]] = []
        for item in items:
            idx = item.get("index") if isinstance(item, dict) else None
            name = item.get("name") if isinstance(item, dict) else None
            if not idx:
                logger.warning("Skipping item without 'index' in %s: %s", resource_key, item)
                continue
            try:
                data = await self.get_detail(resource_key, idx)
                out.append({"index": idx, "name": name or idx, "data": data})
            except DndApiError as e:
                if skip_missing and e.status_code == 404:
                    logger.warning("Skipping missing %s/%s", resource_key, idx)
                    continue
                raise
        return out


async def _run_check() -> None:
    """Quick check: fetch API root, classes list, and one class detail. Run with: python -m app.dnd_client"""
    logging.basicConfig(level=logging.INFO)
    settings = get_settings()
    client = DndApiClient(base_url=settings.DND_API_BASE)
    print("Fetching API root...")
    root = await client.get_api_root()
    print(f"  Resources in manifest: {len(root)}")
    print("Fetching classes list...")
    classes = await client.get_list("classes")
    print(f"  Classes count: {len(classes)}")
    if classes:
        first_index = classes[0].get("index", "")
        print(f"Fetching detail for class: {first_index}...")
        detail = await client.get_detail("classes", first_index)
        print(f"  Keys in detail: {list(detail.keys())[:8]}...")
    print("Done. Client is ready for use (e.g. by seed script).")


if __name__ == "__main__":
    import asyncio
    asyncio.run(_run_check())
