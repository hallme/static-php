#!/usr/bin/env bash
set -euo pipefail

scripts_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# StaticPHP invokes this hook after placing extensions in php-src/ext.
python3 "$scripts_dir/patch-php86-apcu.py" "$PWD/ext/apcu/apc.c"
exec ./buildconf --force
