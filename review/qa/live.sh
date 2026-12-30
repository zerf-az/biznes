#!/bin/bash
set -eu
gh run watch "$1" --repo zerf-az/biznes --exit-status --interval 7 > ribbon-ci-detail.log 2>&1
gh api "repos/zerf-az/biznes/actions/runs/$1" --jq '[.head_sha,.status,.conclusion,.html_url]' |tee ribbon-ci.log
bash deployed.sh "$2" > ribbon-distribution.log & pid=$!
bash webkit.sh ribbon-qa.py live w az,390,direct ru,360,direct en,390,direct > tag-live.log & q=$!
bash webkit.sh ribbon-qa.py live w ru,390,home > final-live.log & r=$!
wait "$pid"
wait "$q"
wait "$r"
PYTHONPATH=/tmp/qrpk python gate-two.py live
