#!/bin/bash
# Bakes ids listed in bake_queue.txt one at a time; ids appended while it runs are picked up. Log: bake_queue.log
cd "$(dirname "$0")"; touch bake_queue.txt bake_done.txt
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
while true; do
  id=$(grep -vxFf bake_done.txt bake_queue.txt | head -n1)
  if [ -z "$id" ]; then for i in $(seq 60); do sleep 60; id=$(grep -vxFf bake_done.txt bake_queue.txt | head -n1); [ -n "$id" ] && break; done; [ -z "$id" ] && break; fi
  echo "$(date +%H:%M) start $id" >> bake_queue.log
  timeout 1500 "$B" -b --python build_$id.py -- render bake > bake_$id.log 2>&1
  (cd ../game && python pack_series2.py $id) >> bake_queue.log 2>&1
  echo "$id" >> bake_done.txt
done
echo "$(date +%H:%M) queue empty" >> bake_queue.log
