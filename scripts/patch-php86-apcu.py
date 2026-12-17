#!/usr/bin/env python3
"""Adapt released APCu's error wrappers to PHP 8.6's four-argument php_verror."""

import sys
from pathlib import Path


def patch(path):
    source = path.read_text()
    old = 'php_verror(NULL, "", verbosity, format, args);'
    new = 'php_verror(NULL, verbosity, format, args);'
    if old not in source:
        # Newer APCu releases may remove these wrappers entirely.
        if new in source or "php_verror(" not in source:
            print("APCu does not need the PHP 8.6 php_verror fix.")
            return
        raise RuntimeError("Unexpected APCu source; review its php_verror calls")
    if source.count(old) != 1:
        raise RuntimeError("Unexpected APCu source; expected one php_verror wrapper")
    path.write_text(source.replace(old, new))
    print("Applied APCu php_verror fix for PHP 8.6.")


if __name__ == "__main__":
    patch(Path(sys.argv[1]))
