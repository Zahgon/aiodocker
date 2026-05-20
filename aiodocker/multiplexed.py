from __future__ import annotations

import asyncio
import struct
import types

import aiohttp

from aiodocker.utils import _DecodeHelper

from . import constants


class MultiplexedResult:
    def __init__(self, response, raw):
        self._response = response

        self._gen = self.fetch
        if raw:
            self._gen = self.fetch_raw

    def __aiter__(self):
        return self

    async def __anext__(self):
        response = await self._gen()

        if not response:
            await self._close()
            raise StopAsyncIteration

        return response



    async def _close(self):
        await self._response.release()


async def multiplexed_result_stream(response, is_tty=False, encoding="utf-8"):
    # if is_tty is True you get a raw output
    log_stream = MultiplexedResult(response, raw=is_tty)

    async for item in _DecodeHelper(log_stream, encoding=encoding):
        yield item


async def multiplexed_result_list(response, is_tty=False, encoding="utf-8"):
    # if is_tty is True you get a raw output
    log_stream = MultiplexedResult(response, raw=is_tty)

    d = []
    async for piece in _DecodeHelper(log_stream, encoding=encoding):
        d.append(piece)
    return d
