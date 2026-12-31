#!/bin/sh
# ./all.sh "tokyo paris" "preview bake"
for c in $1; do ${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender} -b --python-exit-code 1 --python $c.py -- $2 2>&1 | grep -E "Error|line |EXPORT" ; done
