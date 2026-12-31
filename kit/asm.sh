set -e
# assemble.sh <scenedir> <slug> <cover.jpg> <vo.wav> <offset> scene names...
d=$1; slug=$2; cov=$3; vo=$4; off=$5; shift 5
ffmpeg -v error -y -loop 1 -i $cov -t 0.6 -r 30 -vf "scale=1080:1920,format=yuv420p" -c:v libx264 -preset veryfast -crf 18 $d/c0.mp4
echo "file '$PWD/$d/c0.mp4'" > $d/list.txt; durs="0.6"
for n in "$@"; do echo "file '$PWD/$d/$n.mp4'" >> $d/list.txt; durs="$durs $(ffprobe -v error -show_entries format=duration -of csv=p=0 $d/$n.mp4)"; done
ffmpeg -v error -y -f concat -safe 0 -i $d/list.txt -c copy $d/video.mp4
python3 mymix.py $vo $d/audio.wav "$INS" $off $durs
ffmpeg -v error -y -i $d/video.mp4 -i $d/audio.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af "loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 -shortest -movflags +faststart final_$slug.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 final_$slug.mp4
ffmpeg -i final_$slug.mp4 -af ebur128 -f null - 2>&1 | grep "I:" | tail -1
