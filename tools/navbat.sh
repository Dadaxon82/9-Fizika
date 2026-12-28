#!/bin/bash
# Ovoz navbati: /tmp/k/navbat.txt dagi mavzularni birma-bir, uch tilda o‘qiydi. Mavzu qo‘shish: echo 1-7 >> /tmp/k/navbat.txt
cd "$(dirname "$0")/.."; export HF_HUB_DISABLE_XET=1; Q=/tmp/k/navbat.txt
while pgrep -f tools/ovoz2.py >/dev/null; do sleep 3; done
while true; do m=$(head -1 $Q); [ -z "$m" ] && { sleep 10; continue; }; sed -i 1d $Q
for t in uz ru en; do /tmp/k/tts/v/bin/python tools/ovoz2.py /tmp/k/tts $m --til $t > /tmp/k/kk/ov-$m-$t.log 2>&1 & done; wait; echo "$m $(ls js/ovoz | grep -c "^o-$m-")" >> /tmp/k/navbat.log; done
