#!/bin/sh
# shared/hero3d.js + figures.js + three.js -> shared/hero3d.min.js. Needs: npm i
cd "$(dirname "$0")/.." && node_modules/.bin/esbuild shared/hero3d.js --bundle --format=iife --global-name=Hero3D --minify --outfile=shared/hero3d.min.js
