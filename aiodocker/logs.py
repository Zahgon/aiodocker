from __future__ import annotations

import warnings
from collections import ChainMap
from typing import TYPE_CHECKING, Any, Optional

import aiohttp

from .channel import Channel, ChannelSubscriber
from .types import SENTINEL


if TYPE_CHECKING:
    from .containers import DockerContainer
    from .docker import Docker


class DockerLog:
    def __init__(self, docker: "Docker", container: "DockerContainer") -> None:
        self.docker = docker
        self.channel = Channel()
        self.container = container
        self.response: Optional[aiohttp.ClientResponse] = None




    async def stop(self) -> None:
        if self.response:
            await self.response.release()
