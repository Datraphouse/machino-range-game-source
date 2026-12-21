#!/bin/bash
# sequential bake queue: guns listed one per line in bakeq.txt; waits until no other blender runs
cd "$(dirname "$0")"
idle() { for i in 1 2 3; do tasklist | grep -qi "^blender.exe" && return 1; sleep 2; done; return 0; }
while true; do
  g=$(head -1 bakeq.txt 2>/dev/null); [ -z "$g" ] && break
  until idle; do sleep 30; done
  sed -i 1d bakeq.txt
  s=build_$g.py; [ "$g" = pistol ] && s=build_gun.py
  "/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --python $s -- render bake > ../renders/bakeq_$g.log 2>&1
  (cd ../game && python pack_series2.py $g 2>&1 | tail -1)
  echo "DONE $g $(date +%T)"
done
