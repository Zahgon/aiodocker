from __future__ import annotations

import json
from typing import Any, Dict, Mapping, Optional

from .utils import clean_filters


class DockerVolumes:
    def __init__(self, docker):
        self.docker = docker

    async def list(self, *, filters=None):
        """
        Return a list of volumes

        Args:
            filters: a dict with a list of filters

        Available filters:
            dangling=<boolean>
            driver=<volume-driver-name>
            label=<key> or label=<key>:<value>
            name=<volume-name>
        """
        pass

    async def get(self, id):
        data = await self.docker._query_json(f"volumes/{id}", method="GET")
        return DockerVolume(self.docker, data["Name"])


    async def prune(
        self,
        *,
        filters: Optional[Mapping[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Delete unused volumes

        Args:
            filters: Filter expressions to limit which volumes are pruned.
                    Available filters:
                    - label: Only remove volumes with (or without, if label!=<key> is used) the specified labels
                    - all: When set to "true", consider all volumes for pruning and not just anonymous ones
                          When set to "false" or omitted, only consider anonymous volumes for pruning

        Returns:
            Dictionary containing information about deleted volumes and space reclaimed
        """
        pass


class DockerVolume:
    def __init__(self, docker, name):
        self.docker = docker
        self.name = name


