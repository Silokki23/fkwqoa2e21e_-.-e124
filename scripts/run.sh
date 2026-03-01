#!/usr/bin/env bash
set -euo pipefail

"$(dirname "$0")/build.sh"
exec ./build/ossim
