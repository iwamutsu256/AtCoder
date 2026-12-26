#!/bin/bash

for i in $(seq -w 0000 0099); do
    time python main4.py < in/${i}.txt > out4/${i}.txt
done
