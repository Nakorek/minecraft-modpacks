#!/bin/bash
# Wspólny cel wdrożenia. Nie przekazujemy indywidualnych aliasów do instalatora mrpack.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$here/lib/server.sh"
export QNAP_SSH_HOST QNAP_DOCKER_BIN QNAP_DOCKER_CONTAINER
exec python3 -B "$here/lib/atm10a.py" "$@"
