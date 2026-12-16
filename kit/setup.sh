#!/bin/bash
# يجهّز بيئة التصيير في جلسة جديدة: bash kit/setup.sh (من داخل المستودع)
mkdir -p /home/claude/work/chk /home/claude/fonts
cp kit/{render.py,cmds.py,base.py,logo_src.png,photo_src.png,skydive.py,deeds.py} /home/claude/work/
cp kit/sch.ttf kit/cairo-*.ttf /home/claude/fonts/
cp kit/mix.py /tmp/mix.py
pip install -q qrcode --break-system-packages 2>/dev/null
echo "kit ready"
