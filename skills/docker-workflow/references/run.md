# Run setup and diagnosis

## Preflight

1. Check `docker context show`, context endpoint, CLI overrides, `DOCKER_HOST`, and `DOCKER_CONTEXT`. Check server identity, OS, architecture, and version. Bind later calls to the verified target. A remote daemon or Docker Desktop VM can have different limits and paths from the client.
2. Identify the checkout, explicit Compose file and project name. Examine the effective model without printing resolved secrets. Check existing containers, networks, mounts, ports, and concurrent runs. Treat expected shared dependencies as read-only unless the task grants more authority.
3. Check daemon-side disk space, memory, swap, and CPU. Use `docker system df` for Docker accounting and obtain filesystem capacity from the storage host. Shared layers, reclaimable bytes, and sparse VM disk allocation describe different quantities. Compare logical and physical allocation on the relevant host only. Use measured peaks and reserve for concurrent work. If capacity is unknown or insufficient, limit work to a measured pilot or report the blocker.
4. Check the required image version, digest, platform, and service compatibility. Reuse a verified local image or build cache. Avoid redundant builds or pulls. Confirm emulation cost and compatibility before use.

## Isolate the run

Use a unique lowercase `<project>-<environment>-<purpose>-<run-id>` base for the Compose project and resource names. Add role suffixes for multiple resources. Use one fresh run ID per attempt. Add machine-readable labels to containers, volumes, and networks. Use `io.agent.workflow.project`, `environment`, `owner`, `purpose`, and `run-id` under that namespace. Use a stable owner ID. Treat names and labels as identifiers. Check actual permissions separately.

Use a private network. Publish no port unless a client needs it. If a host client needs a port, bind to loopback and check the actual allocation. Use read-only bind mounts for inputs where possible. Avoid privileged mode, host networking and Docker socket mounts unless an explicit requirement justifies them. Use project-approved secret input. Keep secrets out of command arguments, logs, manifest data, and inspection output.

Use `--rm` for one-shot containers when evidence is captured before removal. For an ephemeral MySQL on a supported Linux engine, mount a sized tmpfs at `/var/lib/mysql`. Set its size from measured data, initialization and growth, with enough daemon memory. Tmpfs can use swap. If a persistent mount is required, use a dedicated labeled volume with cleanup authority. An anonymous volume can also persist unless its lifecycle removes it. `--rm` removes associated anonymous volumes but keeps named volumes. A bind mount refers to host files. Build cache has a separate lifetime. Keep shared cache and bind files outside run cleanup.

Use a health check that proves the service can handle the needed operation. Wait for readiness within a finite limit. Recheck only for a demonstrated transient failure or after a change. On failure, inspect the exact run resources. Separate exit code, health error, OOM state, and ENOSPC. Look at daemon-side free space and inode capacity where applicable. Capture bounded sanitized logs before cleanup. Use [examples](examples.md) when adapting a CLI or Compose run.

[Contexts](https://docs.docker.com/engine/manage-resources/contexts/) · [Disk accounting](https://docs.docker.com/reference/cli/docker/system/df/) · [Run options](https://docs.docker.com/reference/cli/docker/container/run/) · [Volumes](https://docs.docker.com/engine/storage/volumes/) · [Tmpfs](https://docs.docker.com/engine/storage/tmpfs/) · [Resource constraints](https://docs.docker.com/engine/containers/resource_constraints/)
