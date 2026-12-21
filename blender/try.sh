#!/bin/bash
# build only, show real errors:  bash try.sh id
"/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --python build_$1.py -- render quick 2>&1 | grep -vE "addon_utils|mcp|unregister|^Fra|Saved|^$" | tail -${2:-14} | cut -c1-400
