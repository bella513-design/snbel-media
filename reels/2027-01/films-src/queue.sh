#!/bin/bash
# renders films one after another in the order of queue.txt (lines may be added while it runs)
export PYTHONPATH=/home/claude/worlds; cd /home/claude/worlds
while [ ! -f salary/fin.done ]; do sleep 5; done
while true; do N=""; while read -r d; do [ -n "$d" ] && [ ! -f f/$d/fin.done ] && N=$d && break; done < queue.txt
 if [ -z "$N" ]; then [ -f queue.stop ] && exit 0; sleep 10; continue; fi
 echo "$(date +%H:%M) start $N" >> queue.log; (cd f/$N && python3 film.py fin > fin.log 2>&1) || { echo "$(date +%H:%M) FAIL $N" >> queue.log; tail -3 f/$N/fin.log >> queue.log; touch f/$N/fin.done; }; echo "$(date +%H:%M) end $N" >> queue.log; done
