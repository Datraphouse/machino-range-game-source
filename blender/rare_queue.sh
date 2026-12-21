#!/bin/bash
# Bakes ids listed in rare_queue.txt one at a time; ids appended while it runs are picked up. Log: rare_queue.log
cd "$(dirname "$0")"; touch rare_queue.txt rare_done.txt
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
while true; do
  id=$(grep -vxFf rare_done.txt rare_queue.txt | head -n1)
  if [ -z "$id" ]; then for i in $(seq 60); do sleep 60; id=$(grep -vxFf rare_done.txt rare_queue.txt | head -n1); [ -n "$id" ] && break; done; [ -z "$id" ] && break; fi
  echo "$(date +%H:%M) start $id" >> rare_queue.log
  timeout 1500 "$B" -b --python build_$id.py -- bake quick > bake_$id.log 2>&1
  (cd ../game && python pack_series2.py $id) >> rare_queue.log 2>&1
  echo "$id" >> rare_done.txt
done
echo "$(date +%H:%M) queue empty" >> rare_queue.log
