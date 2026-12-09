#!/usr/bin/env bash
set -euo pipefail
name="\${1:-}"
if [[ ! "$name" =~ ^[a-z][a-z0-9-]{1,39}$ ]]; then
  echo "Usage: $0 <api-name> (2-40 lowercase letters, numbers and hyphens)" >&2
  exit 2
fi
root="$(cd "$(dirname "\${BASH_SOURCE[0]}")/.." && pwd)"
template="$root/templates/mule-api"
destination="$root/apis/$name"
test -d "$template" || { echo "Template not found: $template" >&2; exit 1; }
test ! -e "$destination" || { echo "Destination already exists: $destination" >&2; exit 1; }
mkdir -p "$(dirname "$destination")"
cp -R "$template" "$destination"
echo "Created $destination"
echo "Set the Maven groupId to your Anypoint organization ID and configure the target space."
echo "Starter endpoint: GET /api/hello"
