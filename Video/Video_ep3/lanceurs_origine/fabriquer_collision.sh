#!/bin/bash
# Séquence « collisions de micro-nœuds ». Usage : bash fabriquer_collision.sh [processus]
set -e; cd "$(dirname "$0")"; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; mkdir -p travail/seg
N=$(python3 -c "import sys;sys.path.insert(0,'scripts');import collision;print(collision.NI)"); export N
[ -f travail/annih.npz ] || python3 scripts/annihilation.py travail/annih.npz 100
seq 0 90 $((N-1)) | xargs -P${1:-3} -I{} sh -c 'f=travail/seg/$(printf %05d {}).mp4; b=$(({}+90)); [ $b -gt $N ] && b=$N; [ -f $f ] || { python3 scripts/collision.py travail/annih.npz travail/seg/tmp_{}.mp4 {} $b && mv travail/seg/tmp_{}.mp4 $f; }'
for i in $(seq 0 90 $((N-1))); do echo "file 'seg/$(printf %05d $i).mp4'"; done > travail/liste.txt
python3 scripts/son_collision.py travail/son.wav
S=ecf_collision_micro_noeuds_FR.mp4
ffmpeg -v error -y -f concat -i travail/liste.txt -i travail/son.wav -c:v libx264 -preset fast -crf 18 -maxrate 20M -bufsize 40M -pix_fmt yuv420p -c:a aac -ar 48000 -b:a 320k -movflags +faststart -metadata title="Collision de micro-nœuds (ECF)" -metadata artist="Pascal Fichant" -metadata copyright="© 2026 Pascal Fichant, CC BY 4.0" $S
ffmpeg -v error -i $S -f null - && echo "Terminé, lecture complète vérifiée : $S"
