#!/bin/bash
# ghep.sh NN -> /tmp/NN_soi.jpg: cảnh mở + cặp trước/sau
n=$1; bpy311 /home/user/book/tools/sheet.py /tmp/${n}_soi.jpg 2 760x350 /tmp/shots/ch$n/s?b1.jpg $(ls /tmp/soi/ch$n/*-truoc.jpg | sed 's/-truoc.jpg//' | while read b; do echo $b-truoc.jpg $b-sau.jpg; done)
