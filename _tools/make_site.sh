#!/bin/sh
# Rebuild the whole site: English pages, then French pages + sitemap
set -e
cd /home/claude/build
python3 build.py
python3 i18n.py build
