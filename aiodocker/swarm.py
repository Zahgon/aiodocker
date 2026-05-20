from __future__ import annotations

from typing import Iterable, Mapping, Optional

from .utils import clean_map


class DockerSwarm:
    def __init__(self, docker) -> None:
        self.docker = docker

    async def init(
        self,
        *,
        advertise_addr: Optional[str] = None,
        data_path_port: Optional[int] = None,
        default_addr_pool: Optional[list] = None,
        listen_addr: str = "0.0.0.0:2377",
        force_new_cluster: bool = False,
        subnet_size: int = 24,
        swarm_spec: Optional[Mapping] = None,
    ) -> str:
        """
        Initialize a new swarm.

        Args:
            ListenAddr: listen address used for inter-manager communication
            AdvertiseAddr: address advertised to other nodes.
            DataPathPort: address or interface to use for data path traffic
            DefaultAddrPool: default subnet pools for global scope networks
            SubnetSize: subnet size of the networks created from the default subnet pool
            ForceNewCluster: Force creation of a new swarm.
            SwarmSpec: User modifiable swarm configuration.

        Returns:
            id of the swarm node
        """
        pass

    async def inspect(self) -> Mapping:
        """
        Inspect a swarm.

        Returns:
            Info about the swarm
        """

        response = await self.docker._query_json("swarm", method="GET")

        return response

    async def join(
        self,
        *,
        remote_addrs: Iterable[str],
        listen_addr: str = "0.0.0.0:2377",
        join_token: str,
        advertise_addr: Optional[str] = None,
        data_path_addr: Optional[str] = None,
    ) -> bool:
        """
        Join a swarm.

        Args:
            listen_addr
                Used for inter-manager communication

            advertise_addr
                Externally reachable address advertised to other nodes.

            data_path_addr
                Address or interface to use for data path traffic.

            remote_addrs
                Addresses of manager nodes already participating in the swarm.

            join_token
                Secret token for joining this swarm.
        """
        pass

    async def leave(self, *, force: bool = False) -> bool:
        """
        Leave a swarm.

        Args:
            force: force to leave the swarm even if the node is a master
        """
        pass
