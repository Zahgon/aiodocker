from __future__ import annotations

import io
import json
import warnings
from typing import (
    TYPE_CHECKING,
    Any,
    AsyncIterator,
    Dict,
    List,
    Literal,
    Mapping,
    Optional,
    Union,
    overload,
)

import aiohttp

from .jsonstream import json_stream_list, json_stream_stream
from .types import SENTINEL, JSONObject, Sentinel, SupportsRead
from .utils import clean_filters, clean_map, compose_auth_header


if TYPE_CHECKING:
    from .docker import Docker


def _has_embedded_tag_or_digest(image_ref: str) -> bool:
    last_segment = image_ref.rsplit("/", 1)[-1]
    return ":" in last_segment or "@" in last_segment


class DockerImages:
    def __init__(self, docker: Docker) -> None:
        self.docker = docker

    async def list(
        self,
        *,
        filters: Optional[Union[Mapping[str, Any], str]] = None,
        **params,
    ) -> List[Any]:
        """
        List of images

        Args:
            filters: Filter expressions for the listing. Accepts a mapping
                like ``{"dangling": ["true"]}``, ``{"label": ["foo=bar"]}``,
                or ``{"reference": ["busybox"]}``. A pre-encoded JSON string
                is also accepted for backwards compatibility, but is
                deprecated and will be removed in 1.0.
            **params: Additional query parameters forwarded to
                ``GET /images/json`` (e.g. ``all``, ``digests``,
                ``shared_size``).
        """
        pass

    async def inspect(self, name: str) -> Dict[str, Any]:
        """
        Return low-level information about an image

        Args:
            name: name of the image
        """
        response = await self.docker._query_json(f"images/{name}/json")
        return response

    async def get(self, name: str) -> Dict[str, Any]:
        warnings.warn(
            """images.get is deprecated and will be removed in the next release,
            please use images.inspect instead.""",
            DeprecationWarning,
            stacklevel=2,
        )
        return await self.inspect(name)


    @overload
    async def pull(
        self,
        from_image: str,
        *,
        auth: Optional[Union[JSONObject, str, bytes]] = None,
        tag: Optional[str] = None,
        repo: Optional[str] = None,
        platform: Optional[str] = None,
        stream: Literal[False] = False,
        timeout: float | Sentinel | None = SENTINEL,
    ) -> List[Dict[str, Any]]: ...

    @overload
    def pull(
        self,
        from_image: str,
        *,
        auth: Optional[Union[JSONObject, str, bytes]] = None,
        tag: Optional[str] = None,
        repo: Optional[str] = None,
        platform: Optional[str] = None,
        stream: Literal[True],
        timeout: float | Sentinel | None = SENTINEL,
    ) -> AsyncIterator[Dict[str, Any]]: ...

    def pull(
        self,
        from_image: str,
        *,
        auth: Optional[Union[JSONObject, str, bytes]] = None,
        tag: Optional[str] = None,
        repo: Optional[str] = None,
        platform: Optional[str] = None,
        stream: bool = False,
        timeout: float | Sentinel | None = SENTINEL,
    ) -> Any:
        """
        Similar to `docker pull`, pull an image locally

        Args:
            fromImage: name of the image to pull, optionally including a tag
                       (``name:tag``) or digest (``name@sha256:...``)
            repo: repository name given to an image when it is imported
            tag: tag to pull. When omitted and ``from_image`` does not embed
                 a tag (``name:tag``) or digest (``name@sha256:...``),
                 defaults to ``"latest"`` to match the behavior of the
                 ``docker pull`` CLI. Pass an empty string explicitly to
                 request the Docker Engine's "pull all tags" behavior. To
                 pull by digest, embed it in ``from_image``.
            platform: platform in the format `os[/arch[/variant]]`
            auth: special {'auth': base64} pull private repo
        """
        pass




    @overload
    async def push(
        self,
        name: str,
        *,
        auth: Optional[Union[JSONObject, str, bytes]] = None,
        tag: Optional[str] = None,
        stream: Literal[False] = False,
        timeout: float | Sentinel | None = SENTINEL,
    ) -> List[Dict[str, Any]]: ...

    @overload
    def push(
        self,
        name: str,
        *,
        auth: Optional[Union[JSONObject, str, bytes]] = None,
        tag: Optional[str] = None,
        stream: Literal[True],
        timeout: float | Sentinel | None = SENTINEL,
    ) -> AsyncIterator[Dict[str, Any]]: ...


    async def tag(self, name: str, repo: str, *, tag: Optional[str] = None) -> bool:
        """
        Tag the given image so that it becomes part of a repository.

        Args:
            name: name/id of the image to be tagged
            repo: the repository to tag in
            tag: the name for the new tag
        """
        pass

    async def delete(
        self, name: str, *, force: bool = False, noprune: bool = False
    ) -> List[Any]:
        """
        Remove an image along with any untagged parent
        images that were referenced by that image

        Args:
            name: name/id of the image to delete
            force: remove the image even if it is being used
                   by stopped containers or has other tags
            noprune: don't delete untagged parent images

        Returns:
            List of deleted images
        """
        pass

    async def prune(
        self,
        *,
        filters: Optional[Mapping[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Delete unused images

        Args:
            filters: Filter expressions to limit which images are pruned.
                    Available filters:
                    - dangling: When set to "true" (or "1"), prune only unused images that are not tagged.
                               When set to "false" (or "0"), prune all unused images.
                    - until: Only remove images created before given timestamp
                    - label: Only remove images with (or without, if label!=<key> is used) the specified labels

        Returns:
            Dictionary containing information about deleted images and space reclaimed
        """
        pass

    async def prune_builds(
        self,
        *,
        reserved_space: Optional[int] = None,
        max_used_space: Optional[int] = None,
        min_free_space: Optional[int] = None,
        all_builds: Optional[bool] = None,
        filters: Optional[Mapping[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Delete builder cache

        Args:
            reserved_space: Amount of disk space in bytes to keep for cache.
            max_used_space: Maximum amount of disk space allowed to keep for cache.
            min_free_space: Target amount of free disk space after pruning.
            all_builds: When true, consider all unused build cache objects for pruning.
                When false, only consider dangling build cache objects for pruning.
            filters: Filter expressions to limit what types of build cache objects are pruned.
                    Available filters:
                    - until: Only remove build cache objects created before given timestamp.
                    - id: id=<id>
                    - parent: parent=<id>
                    - type: type=<string>
                    - description: description=<string>
                    - inuse
                    - shared
                    - private

        Returns:
            Dictionary containing information about deleted caches and space reclaimed
        """
        pass


    @overload
    async def build(
        self,
        *,
        remote: Optional[str] = None,
        fileobj: Optional[SupportsRead[bytes]] = None,
        path_dockerfile: Optional[str] = None,
        tag: Optional[str] = None,
        quiet: bool = False,
        nocache: bool = False,
        buildargs: Optional[Mapping[str, str]] = None,
        pull: bool = False,
        rm: bool = True,
        forcerm: bool = False,
        labels: Optional[Mapping[str, str]] = None,
        platform: Optional[str] = None,
        stream: Literal[False] = False,
        encoding: Optional[str] = None,
        timeout: float | aiohttp.ClientTimeout | Sentinel | None = SENTINEL,
    ) -> List[Dict[str, Any]]:
        pass

    @overload
    def build(
        self,
        *,
        remote: Optional[str] = None,
        fileobj: Optional[SupportsRead[bytes]] = None,
        path_dockerfile: Optional[str] = None,
        tag: Optional[str] = None,
        quiet: bool = False,
        nocache: bool = False,
        buildargs: Optional[Mapping[str, str]] = None,
        pull: bool = False,
        rm: bool = True,
        forcerm: bool = False,
        labels: Optional[Mapping[str, str]] = None,
        platform: Optional[str] = None,
        stream: Literal[True],
        encoding: Optional[str] = None,
        timeout: float | aiohttp.ClientTimeout | Sentinel | None = SENTINEL,
    ) -> AsyncIterator[Dict[str, Any]]:
        pass

    def build(
        self,
        *,
        remote: Optional[str] = None,
        fileobj: Optional[SupportsRead[bytes]] = None,
        path_dockerfile: Optional[str] = None,
        tag: Optional[str] = None,
        quiet: bool = False,
        nocache: bool = False,
        buildargs: Optional[Mapping[str, str]] = None,
        pull: bool = False,
        rm: bool = True,
        forcerm: bool = False,
        labels: Optional[Mapping[str, str]] = None,
        platform: Optional[str] = None,
        stream: bool = False,
        encoding: Optional[str] = None,
        timeout: float | aiohttp.ClientTimeout | Sentinel | None = SENTINEL,
    ) -> Any:
        """
        Build an image given a remote Dockerfile
        or a file object with a Dockerfile inside

        Args:
            path_dockerfile: path within the build context to the Dockerfile
            remote: a Git repository URI or HTTP/HTTPS context URI
            tag: a name and optional tag to apply to the image
            quiet: suppress verbose build output
            nocache: do not use the cache when building the image
            rm: remove intermediate containers after a successful build
            pull: downloads any updates to the FROM image in Dockerfiles
            encoding: set `Content-Encoding` for the file object your send
            forcerm: always remove intermediate containers, even upon failure
            labels: arbitrary key/value labels to set on the image
            platform: platform in the format `os[/arch[/variant]]`
            fileobj: a tar archive compressed or not
            timeout: timeout for the build operation (infinite by default)
        """
        pass

    def export_image(
        self,
        name: str,
        timeout: float | aiohttp.ClientTimeout | Sentinel | None = SENTINEL,
    ):
        """
        Get a tarball of an image by name or id.

        Args:
            name: name/id of the image to be exported
            timeout: timeout for the export operation (infinite by default)

        Returns:
            Streamreader of tarball image
        """
        pass

    def import_image(
        self,
        data,
        stream: bool = False,
        timeout: float | aiohttp.ClientTimeout | Sentinel | None = SENTINEL,
    ):
        """
        Import tarball of image to docker.

        Args:
            data: tarball data of image to be imported
            stream: stream the response
            timeout: timeout for the import operation (infinite by default)

        Returns:
            Tarball of the image
        """
        pass


class _ExportCM:
    def __init__(self, cm):
        self._cm = cm

    async def __aenter__(self):
        resp = await self._cm.__aenter__()
        return resp.content

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        return await self._cm.__aexit__(exc_type, exc_val, exc_tb)
