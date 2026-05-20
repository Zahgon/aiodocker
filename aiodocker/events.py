from __future__ import annotations

import asyncio
import datetime as dt
import warnings
from collections import ChainMap

from .channel import Channel
from .jsonstream import json_stream_stream
from .types import SENTINEL, Sentinel


class DockerEvents:
    def __init__(self, docker):
        self.docker = docker
        self.channel = Channel()
        self.json_stream = None
        self.task = None


    def subscribe(self, *, create_task=True, **params):
        """Subscribes to the Docker events channel. Use the keyword argument
        create_task=False to prevent automatically spawning the background
        tasks that listen to the events.

        This function returns a ChannelSubscriber object.
        """
        pass


    async def run(self, *, timeout: float | Sentinel | None = SENTINEL, **params):
        """
        Query the events endpoint of the Docker daemon.

        Publish messages inside the asyncio queue.

        Args:
            timeout: The timeout for the events stream (infinite by default).
        """
        pass

    async def stop(self):
        if self.json_stream is not None:
            await self.json_stream._close()
        if self.task:
            self.task.cancel()
            try:
                await self.task
            except asyncio.CancelledError:
                pass
            finally:
                self.task = None
