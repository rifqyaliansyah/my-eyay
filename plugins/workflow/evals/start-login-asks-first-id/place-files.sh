#!/usr/bin/env bash
set -eu
cp -R "$(dirname "$0")/files/." .
if [ -f gitignore.txt ]; then mv gitignore.txt .gitignore; fi
