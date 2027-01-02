set -e
python build.py
node --check dist/game.js
node braking.cjs >braking.log
node exposure.cjs >exposure.log
node gait.cjs >gait.log
python validate_light.py >light.log
python migration.py >migration.log &
m=$!
python -u test.py 2 >test.log &
t=$!
python -u hud.py 2 >hud.log &
h=$!
wait $t
wait $h
wait $m
python compare.py >compare.log
python audit.py
