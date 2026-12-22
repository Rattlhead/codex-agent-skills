# CLI and Compose examples

Use the preflight, manifest and cleanup procedures before applying these fragments. Set the variables from verified run inputs. `IMAGE` is a compatible pinned local MySQL image. `TMPFS_BYTES` is a measured capacity. Provide credentials through a protected, prechecked file mount and the image's file-based input.

```sh
docker --context "$CTX" run --rm --pull never --cidfile "$CIDFILE" --name "$RUN_BASE-mysql" \
  --label "io.agent.workflow.project=$PROJECT" \
  --label "io.agent.workflow.environment=$ENVIRONMENT" \
  --label "io.agent.workflow.owner=$OWNER" \
  --label "io.agent.workflow.purpose=$PURPOSE" \
  --label "io.agent.workflow.run-id=$RUN_ID" \
  --network "$RUN_NETWORK" --tmpfs "/var/lib/mysql:size=$TMPFS_BYTES" \
  --mount "type=bind,src=$PASSWORD_FILE,dst=/run/secrets/mysql_root,readonly" \
  -e MYSQL_ROOT_PASSWORD_FILE=/run/secrets/mysql_root "$IMAGE"
```

Use a fresh path in the private run directory for `CIDFILE`. Record the container ID from that file before dependent work. The example runs in the foreground. For a supervised detached service, capture its returned ID and readiness through the lifecycle controller. Keep sanitized failure evidence before removal. For Compose, adapt [compose.yaml](../assets/compose.yaml). Pass the verified context and an explicit project name through `docker --context "$CTX" compose -p "$RUN_BASE" -f "$FILE"`. Apply the manifest to any generated container and network IDs.
