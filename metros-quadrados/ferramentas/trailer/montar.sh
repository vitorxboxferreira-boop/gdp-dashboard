#!/bin/bash
set -e
cd "$(dirname "$0")"
mkdir -p clips
ORDER="k:c1 f:aereo k:c2 f:sala f:cozinha f:quarto k:c3 f:carros f:atacadao k:c4 f:beirario f:arena k:c5 f:piramides f:praia f:vendedor f:cruzeiro f:liberdade f:cristo f:megaloja k:c6 f:noite k:c7 f:terceira k:logo"
: > lista.txt
for it in $ORDER; do t=${it%%:*}; n=${it#*:}; out=clips/$n.mp4
  if [ ! -s $out ]; then
    if [ $t = k ]; then
      ffmpeg -y -loglevel error -framerate 30 -i k_$n/%04d.jpg -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -r 30 $out
    else
      ffmpeg -y -loglevel error -framerate 15 -i f_$n/%04d.jpg -vf "tpad=stop_mode=clone:stop=4,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,trim=end_frame=$(( $(ls f_$n | wc -l) * 2 )),setpts=PTS-STARTPTS,crop=1280:536:0:92,eq=contrast=1.07:saturation=1.14:gamma=0.98,vignette=PI/5,pad=1280:720:0:92:black,fade=in:0:4,fade=out:st=$(python3 -c "print(len(__import__('os').listdir('f_$n'))/15-0.14)"):d=0.14" -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -r 30 $out
    fi
  fi
  echo "file '$out'" >> lista.txt
done
ffmpeg -y -loglevel error -f concat -safe 0 -i lista.txt -c copy video_sem_audio.mp4
ffmpeg -y -loglevel error -i video_sem_audio.mp4 -i trilha.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart trailer.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 trailer.mp4
