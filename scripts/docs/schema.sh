#!/usr/bin/env bash
# PostgreSQL descartável. Nenhuma URL ou credencial externa é utilizada.
set -euo pipefail
root=$(git rev-parse --show-toplevel)
out=${1:?Informe o diretório de saída}
mkdir -p "$out"
tmp=$(mktemp -d)
container=
cleanup() {
  if [[ -n "$container" ]]; then docker rm -fv "$container" >/dev/null; fi
  rm -rf "$tmp"
}
trap cleanup EXIT
asset=tbls_v1.97.0_linux_amd64.tar.gz
curl -fsSL --retry 3 "https://github.com/k1LoW/tbls/releases/download/v1.97.0/$asset" -o "$tmp/$asset"
(cd "$tmp" && echo "43c81f408495d9b626d0265a6ebb57c6d1c4a5e072d3eecc3e88825cc6c64e9a  $asset" | sha256sum -c - && tar -xzf "$asset")
password=$(openssl rand -hex 24)
image=postgres:17-alpine@sha256:eee6c6e1b0894fa4fe0075eb054af9fd1cf39a35321c2d4110626cfe506411fb
container=$(docker run -d -p 127.0.0.1::5432 -e POSTGRES_PASSWORD="$password" "$image")
for _ in {1..60}; do
  if docker exec "$container" pg_isready -h 127.0.0.1 -U postgres >/dev/null 2>&1; then break; fi
  sleep 1
done
port=$(docker port "$container" 5432/tcp | cut -d: -f2)
export QA_DATABASE_URL="jdbc:postgresql://127.0.0.1:$port/postgres" QA_DATABASE_USERNAME=postgres QA_DATABASE_PASSWORD="$password" DATABASE_SCHEMA=public
mvn -q -f "$root/Backend/pom.xml" -Dtest=DatabaseDomainsIT test
tool=$(find "$tmp" -type f -name tbls)
"$tool" out -t json "postgres://postgres:$password@127.0.0.1:$port/postgres?sslmode=disable" > "$tmp/catalog.json"
python3 "$root/scripts/docs/modelo.py" "$tmp/catalog.json" "$out"
