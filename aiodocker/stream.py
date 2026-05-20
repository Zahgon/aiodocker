from __future__ import annotations

import socket
import struct
import warnings
from types import TracebackType
from typing import TYPE_CHECKING, Awaitable, Callable, NamedTuple, Optional, Tuple, Type

import aiohttp
import attrs
from yarl import URL

from .exceptions import DockerError


if TYPE_CHECKING:
    from .docker import Docker


class Message(NamedTuple):
    stream: int
    data: bytes


class Stream:
    _resp: aiohttp.ClientResponse | None

    def __init__(
        self,
        docker: "Docker",
        setup: Callable[[], Awaitable[Tuple[URL, Optional[bytes], bool]]],
        timeout: Optional[aiohttp.ClientTimeout] = None,
    ) -> None:
        self._setup = setup
        self.docker = docker
        self._resp = None
        self._closed = False
        self._timeout = timeout
        self._queue: Optional[aiohttp.FlowControlDataQueue[Message]] = None


    async def read_out(self) -> Optional[Message]:
        """Read from stdout or stderr."""
        pass

    async def write_in(self, data: bytes) -> None:
        """Write into stdin."""
        pass

    async def close(self) -> None:
        if self._resp is None:
            return
        if self._closed:
            return
        self._closed = True
        assert self._resp.connection is not None
        transport = self._resp.connection.transport
        if transport and transport.can_write_eof():
            transport.write_eof()
        self._resp.close()

    async def __aenter__(self) -> Stream:
        await self._init()
        return self

    async def __aexit__(
        self,
        exc_typ: Type[BaseException],
        exc_val: BaseException,
        exc_tb: TracebackType,
    ) -> Optional[bool]:
        await self.close()
        return None

    def __del__(self, _warnings=warnings) -> None:
        if self._resp is not None:
            return
        if not self._closed:
            warnings.warn("Unclosed ExecStream", ResourceWarning)


class _ExecParser:
    def __init__(self, queue, tty=False) -> None:
        self.queue = queue
        self.tty = tty
        self.header_fmt = struct.Struct(">BxxxL")
        self._buf = bytearray()



