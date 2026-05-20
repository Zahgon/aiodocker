from __future__ import annotations

import json
from typing import (
    Any,
    AsyncIterator,
    List,
    Mapping,
    MutableMapping,
    Optional,
    Sequence,
    Union,
)

from .multiplexed import multiplexed_result_list, multiplexed_result_stream
from .utils import (
    clean_filters,
    clean_map,
    clean_networks,
    compose_auth_header,
    format_env,
)


class DockerServices:
    def __init__(self, docker):
        self.docker = docker

    async def list(
        self,
        *,
        filters: Optional[Mapping[str, str | Sequence[str]]] = None,
    ) -> List[Mapping]:
        """
        Return a list of services

        Args:
            filters: a dict with a list of filters

        Available filters:
            id=<service id>
            label=<service label>
            mode=["replicated"|"global"]
            name=<service name>
        """
        pass

    async def create(
        self,
        task_template: Mapping[str, Any],
        *,
        name: Optional[str] = None,
        labels: Optional[Mapping[str, str]] = None,
        mode: Optional[Mapping] = None,
        update_config: Optional[Mapping] = None,
        rollback_config: Optional[Mapping] = None,
        networks: Optional[List] = None,
        endpoint_spec: Optional[Mapping] = None,
        auth: Optional[Union[MutableMapping, str, bytes]] = None,
        registry: Optional[str] = None,
    ) -> Mapping[str, Any]:
        """
        Create a service

        Args:
            task_template: user modifiable task configuration
            name: name of the service
            labels: user-defined key/value metadata
            mode: scheduling mode for the service
            update_config: update strategy of the service
            rollback_config: rollback strategy of the service
            networks: array of network names/IDs to attach the service to
            endpoint_spec: ports to expose
            auth: authentication information, can be a string, dict or bytes
            registry: used when auth is specified, it provides domain/IP of
                the registry without a protocol

        Returns:
            a dict with info of the created service
        """
        pass

    async def update(
        self,
        service_id: str,
        version: str,
        *,
        image: Optional[str] = None,
        rollback: bool = False,
    ) -> bool:
        """
        Update a service.
        If rollback is True image will be ignored.

        Args:
            service_id: ID or name of the service.
            version: Version of the service that you want to update.
            rollback: Rollback the service to the previous service spec.

        Returns:
            True if successful.
        """
        if image is None and rollback is False:
            raise ValueError("You need to specify an image.")

        inspect_service = await self.inspect(service_id)
        spec = inspect_service["Spec"]

        if image is not None:
            spec["TaskTemplate"]["ContainerSpec"]["Image"] = image

        params = {"version": version}
        if rollback is True:
            params["rollback"] = "previous"

        data = json.dumps(clean_map(spec))

        await self.docker._query_json(
            f"services/{service_id}/update",
            method="POST",
            data=data,
            params=params,
        )
        return True

    async def delete(self, service_id: str) -> bool:
        """
        Remove a service

        Args:
            service_id: ID or name of the service

        Returns:
            True if successful
        """
        pass

    async def inspect(self, service_id: str) -> Mapping[str, Any]:
        """
        Inspect a service

        Args:
            service_id: ID or name of the service

        Returns:
            a dict with info about a service
        """

        response = await self.docker._query_json(f"services/{service_id}", method="GET")
        return response

    def logs(
        self,
        service_id: str,
        *,
        details: bool = False,
        follow: bool = False,
        stdout: bool = False,
        stderr: bool = False,
        since: int = 0,
        timestamps: bool = False,
        is_tty: bool = False,
        tail: str = "all",
    ) -> Union[str, AsyncIterator[str]]:
        """
        Retrieve logs of the given service

        Args:
            details: show service context and extra details provided to logs
            follow: return the logs as a stream.
            stdout: return logs from stdout
            stderr: return logs from stderr
            since: return logs since this time, as a UNIX timestamp
            timestamps: add timestamps to every log line
            is_tty: the service has a pseudo-TTY allocated
            tail: only return this number of log lines
                  from the end of the logs, specify as an integer
                  or `all` to output all log lines.


        """
        pass


