#!/bin/bash
# Convert the selected WebGL captures to the book's fixed poster format.
set -eu
for n in "$@"; do
  convert "/tmp/poster-$n.jpg" -resize '960x520^' -gravity center -extent 960x520 -quality 82 "ch$n/textures/poster.webp"
done
