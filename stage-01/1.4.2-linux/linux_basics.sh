#!/usr/bin/env bash
# Topic: 1.4.2 Linux
# Run: bash stage-01/1.4.2-linux/linux_basics.sh
# Use case: the commands you use daily on a server: files, search, pipes, permissions.
# Everything happens inside a temp folder.
set -e
DIR=$(mktemp -d)
cd "$DIR"
echo "folder: (temp folder)"

mkdir logs                                             # make a folder
printf "INFO start\nERROR db down\nINFO retry\nERROR db down\nINFO ok\n" > logs/app.log
ls logs                                                # list files

echo "--- cat + grep: only error lines"
grep "ERROR" logs/app.log

echo "--- pipe: count error lines"
grep "ERROR" logs/app.log | wc -l                      # | sends output of left to right

echo "--- sort + uniq: which message repeats?"
cut -d' ' -f2- logs/app.log | sort | uniq -c | sort -rn | head -n 1

echo "--- permissions"
echo "echo hi" > run.sh
chmod 644 run.sh && ls -l run.sh | cut -c1-10          # rw-r--r--  (not runnable)
chmod +x run.sh  && ls -l run.sh | cut -c1-10          # rwxr-xr-x  (runnable)
./run.sh

echo "--- find: all .log files"
find . -name "*.log"

echo "--- environment variable"
export APP_ENV=production
echo "APP_ENV is $APP_ENV"
