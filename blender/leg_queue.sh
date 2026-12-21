#!/bin/bash
# Bakes ids listed in leg_queue.txt one at a time; ids appended while it runs are picked up. Log: leg_queue.log
cd "$(dirname "$0")"; touch leg_queue.txt leg_done.txt
if [ -f leg_queue.lock ] && [ $(( $(date +%s) - $(stat -c %Y leg_queue.lock) )) -lt 120 ]; then exit 0; fi
( while true; do touch leg_queue.lock; sleep 30; done ) & HB=$!; trap "kill $HB; rm -f leg_queue.lock" EXIT
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
while true; do
  id=$(grep -vxFf leg_done.txt leg_queue.txt | head -n1)
  if [ -z "$id" ]; then for i in $(seq 60); do sleep 60; id=$(grep -vxFf leg_done.txt leg_queue.txt | head -n1); [ -n "$id" ] && break; done; [ -z "$id" ] && break; fi
  echo "$(date +%H:%M) start $id" >> leg_queue.log
  timeout 1500 "$B" -b --python build_$id.py -- bake quick > bake_$id.log 2>&1
  (cd ../game && python pack_series2.py $id) >> leg_queue.log 2>&1
  echo "$id" >> leg_done.txt
done
echo "$(date +%H:%M) queue empty" >> leg_queue.log
