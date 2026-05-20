from __future__ import annotations

import json
from typing import Any, Dict, List, Mapping, Optional, Sequence

from .utils import clean_filters


class DockerNetworks:
    def __init__(self, docker):
        self.docker = docker

    async def list(
        self,
        *,
        filters: Optional[Mapping[str, str | Sequence[str]]] = None,
    ) -> List[Dict[str, Any]]:
        """
        Return a list of networks

        Args:
            filters: a dict with a list of filters

        Available filters:
            dangling=<boolean>
            driver=<driver-name>
            id=<network-id>
            label=<key> or label=<key>=<value> of a network label.
            name=<network-name>
            scope=["swarm"|"global"|"local"]
            type=["custom"|"builtin"]
        """
        pass


    async def get(self, net_specs: str) -> DockerNetwork:
        data = await self.docker._query_json(f"networks/{net_specs}", method="GET")
        return DockerNetwork(self.docker, data["Id"])

    async def prune(
        self,
        *,
        filters: Optional[Mapping[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Delete unused networks

        Args:
            filters: Filter expressions to limit which networks are pruned.
                    Available filters:
                    - until: Only remove networks created before given timestamp
                    - label: Only remove networks with (or without, if label!=<key> is used) the specified labels

        Returns:
            Dictionary containing information about deleted networks
        """
        pass


class DockerNetwork:
    def __init__(self, docker, id_):
        self.docker = docker
        self.id = id_




