from __future__ import annotations

import os
from datetime import datetime, timezone

from platform_resource_runtime import PlatformResourceRuntime


def required_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise SystemExit(f"missing required environment variable: {name}")
    return value


def main() -> None:
    secret_name = required_env("PLATFORM_RESOURCE_SECRET_NAME")

    runtime = PlatformResourceRuntime.from_env()
    table = runtime.dynamodb_table_from_secret(secret_name)

    now = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    item = {
        table.metadata.partition_key: "example-secret-001",
        "action": "runtime-example-write",
        "actor": "platform-resource-runtime-example",
        "created_by": "python-example",
    }
    sort_value = None
    if table.metadata.sort_key:
        sort_value = now
        item[table.metadata.sort_key] = sort_value

    table.put_item(item)
    fetched = table.get_item(
        partition_value=item[table.metadata.partition_key],
        sort_value=sort_value,
        consistent_read=True,
    )

    print("Connected table:", table.metadata.table_name)
    print("Secret used:", secret_name)
    print("Inserted item:", item)
    print("Fetched item:", fetched)


if __name__ == "__main__":
    main()
