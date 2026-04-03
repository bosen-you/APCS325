#!/bin/bash

git add .
echo "輸入 commit 訊息"
read msg
git commit -m "msg"
git push -u origin main
