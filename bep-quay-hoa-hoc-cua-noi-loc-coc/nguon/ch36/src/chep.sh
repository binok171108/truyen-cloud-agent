#!/bin/bash
# mượn nguyên: mẹt bánh phồng tôm (ch20), đĩa bánh xương của Cún Bơ (ch02), bốn người lớn các chương trước
B=/home/user/book; D=$B/ch36; mkdir -p $D/src/_raw/props $D/models/cast
cp $B/ch20/src/_raw/props/mamno.glb $B/ch02/src/_raw/props/diacun.glb $D/src/_raw/props/
cp $B/ch02/models/cast/cosuong.glb $B/ch06/models/cast/bacto.glb $B/ch20/models/cast/cout.glb $B/ch23/models/cast/banep.glb $D/models/cast/
