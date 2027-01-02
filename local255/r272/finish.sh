set -e
python -u mobile.py 2 >mobile.log 2>&1
python build.py
node --check dist/game.js
node gait.cjs >gait.log
python test.py 2 >test.log &
t=$!
python migration.py >migration.log &
m=$!
node check.cjs >sim.log &
n=$!
wait $t
wait $m
wait $n
python hud.py 2 >hud.log
python audit.py
