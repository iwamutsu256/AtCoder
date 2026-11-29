#!/bin/bash

for i in $(seq -w 0000 0099); do
    time python ai4.py < in/${i}.txt > out_ai4/${i}.txt
done
