set -e
k=$1; slug=$2; cov=$3
ffmpeg -v error -y -loop 1 -i $cov -t 0.6 -r 30 -vf "scale=1080:1920,format=yuv420p" -c:v libx264 -preset veryfast -crf 18 ${k}scenes/s0.mp4
ls ${k}scenes/s[0-9].mp4 | sort -V | sed "s|^|file '$PWD/|;s|$|'|" > ${k}_list.txt
ffmpeg -v error -y -f concat -safe 0 -i ${k}_list.txt -c copy ${k}_video.mp4
durs=$(for f in $(ls ${k}scenes/s[0-9].mp4 | sort -V); do ffprobe -v error -show_entries format=duration -of csv=p=0 $f; done | tr '\n' ' ')
python3 /tmp/mix.py vo_$slug.wav ${k}_audio.wav $durs
ffmpeg -v error -y -i ${k}_video.mp4 -i ${k}_audio.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af "loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 -shortest -movflags +faststart final_$slug.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 final_$slug.mp4
ffmpeg -i final_$slug.mp4 -af ebur128 -f null - 2>&1 | grep -A1 "Integrated" | tail -2
