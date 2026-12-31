#!/bin/sh
# From the project root: tools/build_city.sh "tokyo seoul" bakes, packs, trims the light map, prints sizes.
for c in $1; do (cd blender && ./all.sh $c bake) && node tools/pack.mjs $c && node tools/shrink.mjs $c; ls -la public/cities/$c.* | awk '{print $5,$9}'; done
