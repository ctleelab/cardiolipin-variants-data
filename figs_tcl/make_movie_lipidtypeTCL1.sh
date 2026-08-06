#!/usr/bin/env bash

#framerate" how long each image is shown in seconds 
#start_number: the first image to index
#-i: jpg images inputed 
#-c:v video encoder used
#crf : quality vs file size
#pix_fmt: pixel format
#  -vf "scale=ceil(iw/2)*2:ceil(ih/2)*2,format=rgb24" \
# for the MD simulations the format needs to be .tga
system="TCL1prod"
view="side"

ffmpeg \
-framerate 10 \
-pattern_type glob \
-i "/scratch/local/montsecampa/cardiolipin-variants-data/cardiolipin-variants-data/figs_tcl/visualioutput/$system/$view/frame*.tga" \
-c:v libx264 \
-pix_fmt yuv420p \
TCL1prod_side.mp4
# Delete the frames after ffmpeg finishes
#rm final.top-DPPC-DPPA-strain.2-lipidtype.*.jpg

