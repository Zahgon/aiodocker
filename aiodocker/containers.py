from __future__ import annotations

import json
import shlex
import tarfile
from contextlib import AbstractAsyncContextManager
from typing import (
    TYPE_CHECKING,
    Any,
    AsyncIterator,
    Dict,
    List,
    Literal,
    Mapping,
    Optional,
    Sequence,
    Tuple,
    Union,
    overload,
)

from aiohttp import ClientResponse, ClientTimeout, ClientWebSocketResponse
from multidict import MultiDict
from yarl import URL

from .exceptions import DockerContainerError, DockerError
from .execs import Exec
from .jsonstream import json_stream_list, json_stream_stream
from .logs import DockerLog
from .multiplexed import multiplexed_result_list, multiplexed_result_stream
from .stream import Stream
from .types import SENTINEL, JSONObject, MutableJSONObject, PortInfo, Sentinel
from .utils import clean_filters, identical, parse_result


if TYPE_CHECKING:
    from .docker import Docker


class DockerContainers:
    def __init__(self, docker: Docker) -> None:
        self.docker = docker




    async def run(
        self,
        config: JSONObject,
        *,
        auth: Optional[Union[Mapping, str, bytes]] = None,
        name: Optional[str] = None,
    ) -> DockerContainer:
        """
        Create and start a container.

        If container.start() will raise an error the exception will contain
        a `container_id` attribute with the id of the container.

        Use `auth` for specifying credentials for pulling absent image from
        a private registry.
        """
        pass

    async def get(self, container_id: str, **kwargs) -> DockerContainer:
        data = await self.docker._query_json(
            f"containers/{container_id}/json",
            method="GET",
            params=kwargs,
        )
        return DockerContainer(self.docker, **data)


    def exec(self, exec_id: str) -> Exec:
        """Return Exec instance for already created exec object."""
        pass

    async def prune(
        self,
        *,
        filters: Optional[Mapping[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Delete stopped containers

        Args:
            filters: Filter expressions to limit which containers are pruned.
                    Available filters:
                    - until: Only remove containers created before given timestamp
                    - label: Only remove containers with (or without, if label!=<key> is used) the specified labels

        Returns:
            Dictionary containing information about deleted containers and space reclaimed
        """
        pass


class DockerContainer:
    _container: Dict[str, Any]
    _id: str

    def __init__(self, docker: Docker, **kwargs) -> None:
        self.docker = docker
        self._container = kwargs
        _id = self._container.get(
            "id", self._container.get("ID", self._container.get("Id"))
        )
        if _id is None:
            raise ValueError(
                "DockerContainer should be initialized with explicit container ID."
            )
        self._id = _id
        self.logs = DockerLog(docker, self)


    @overload
    async def log(
        self,
        *,
        stdout: bool = False,
        stderr: bool = False,
        follow: Literal[False] = False,
        timeout: float | ClientTimeout | Sentinel | None = SENTINEL,
        **kwargs,
    ) -> List[str]: ...

    @overload
    def log(
        self,
        *,
        stdout: bool = False,
        stderr: bool = False,
        follow: Literal[True],
        timeout: float | ClientTimeout | Sentinel | None = SENTINEL,
        **kwargs,
    ) -> AsyncIterator[str]: ...







    async def stop(
        self,
        *,
        t: int | None = None,
        signal: str | None = None,
        timeout: float | ClientTimeout | Sentinel | None = SENTINEL,
    ) -> None:
        """Stop the container.

        Args:
            t: Number of seconds to wait for the container to stop before killing it.
                If None, uses the container's configured stop timeout (default 10 seconds).
                This is a Docker API parameter that controls the graceful shutdown period.
            signal: Signal to send to the container (e.g., "SIGTERM", "SIGKILL").
                If None, uses the default SIGTERM signal.
                This parameter may not be supported in older Docker API versions.
            timeout: HTTP request timeout for the stop operation (infinite by default).
                This controls how long to wait for the Docker daemon to respond,
                not the container stop duration.
        """
        params: Dict[str, Any] = {}
        if t is not None:
            params["t"] = t
        if signal is not None:
            params["signal"] = signal

        # Default to infinite timeout for stop operations
        timeout_config = self.docker._resolve_long_running_timeout(timeout)

        async with self.docker._query(
            f"containers/{self._id}/stop",
            method="POST",
            params=params,
            timeout=timeout_config,
        ):
            pass


    async def restart(
        self,
        *,
        t: int | None = None,
        timeout: float | ClientTimeout | Sentinel | None = SENTINEL,
    ) -> None:
        """Restart the container.

        Args:
            t: Number of seconds to wait for the container to stop before killing it.
                If None, uses the container's configured stop timeout (default 10 seconds).
                This is a Docker API parameter that controls the graceful shutdown period.
            timeout: HTTP request timeout for the restart operation (infinite by default).
                This controls how long to wait for the Docker daemon to respond,
                not the container restart duration.
        """
        pass

    async def kill(
        self,
        *,
        signal: str | None = None,
        timeout: float | ClientTimeout | Sentinel | None = SENTINEL,
    ) -> None:
        """Kill the container by sending a signal.

        Args:
            signal: Signal to send to the container (e.g., "SIGKILL", "SIGTERM", "SIGHUP").
                Can be a signal name (with or without SIG prefix) or a signal number.
                If None, uses the default SIGKILL signal.
            timeout: HTTP request timeout for the kill operation.
        """
        pass


    async def delete(
        self,
        *,
        force: bool = False,
        v: bool = False,
        link: bool = False,
        timeout: float | ClientTimeout | Sentinel | None = SENTINEL,
    ) -> None:
        """Remove the container.

        Args:
            force: If True, kill the container before removing it (using SIGKILL).
                If False, the container must be stopped before it can be removed.
            v: If True, remove anonymous volumes associated with the container.
            link: If True, remove the specified link (legacy networking feature).
            timeout: HTTP request timeout for the delete operation.
        """
        pass





    @overload
    def stats(
        self,
        *,
        stream: Literal[True] = True,
        timeout: float | ClientTimeout | Sentinel | None = SENTINEL,
    ) -> AsyncIterator[Dict[str, Any]]: ...

    @overload
    async def stats(
        self,
        *,
        stream: Literal[False],
        timeout: float | ClientTimeout | Sentinel | None = SENTINEL,
    ) -> List[Dict[str, Any]]: ...






    async def commit(
        self,
        *,
        repository: Optional[str] = None,
        tag: Optional[str] = None,
        message: Optional[str] = None,
        author: Optional[str] = None,
        changes: Optional[Union[str, Sequence[str]]] = None,
        config: Optional[Dict[str, Any]] = None,
        pause: bool = True,
        timeout: float | ClientTimeout | Sentinel | None = SENTINEL,
    ) -> Dict[str, Any]:
        """
        Commit a container to an image. Similar to the ``docker commit``
        command.
        """
        pass

    async def top(self, *, ps_args: Optional[str] = None) -> Dict[str, Any]:
        """List processes running inside the container.

        Args:
            ps_args: Arguments passed to ``ps`` (e.g. ``"aux"``).
                If ``None``, the Docker daemon default is used.

        Returns:
            Dict with ``Titles`` (column names) and ``Processes``
            (list of rows) keys, as returned by the Docker API.
        """
        pass



    def __getitem__(self, key: str) -> Any:
        return self._container[key]

    def __contains__(self, key: str) -> bool:
        return key in self._container
