#!/usr/bin/env bash
# Springdoc existe apenas na cópia temporária. Não é instalado no produto.
set -euo pipefail
root=$(git rev-parse --show-toplevel)
out=${1:?Informe o diretório de saída}
mkdir -p "$out"
out=$(realpath "$out")
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -r "$root/Backend/src" "$root/Backend/pom.xml" "$work/"
python3 - "$work/pom.xml" <<'PY'
import sys
from pathlib import Path
p = Path(sys.argv[1])
p.write_text(p.read_text().replace('<dependencies>', '''<dependencies>
        <dependency><groupId>org.springdoc</groupId><artifactId>springdoc-openapi-starter-webmvc-api</artifactId><version>3.3.0</version><scope>test</scope></dependency>''', 1))
PY
cp "$root/scripts/docs/OpenApiDocTest.java" "$work/src/test/java/br/com/fooddelivery/"
for profile in dev-h2 homologacao; do
  DOCS_OUTPUT="$out/openapi-$profile.json" SPRING_PROFILES_ACTIVE="$profile" JWT_SECRET=$(openssl rand -base64 48) mvn -q -f "$work/pom.xml" -Dtest=OpenApiDocTest test
done
