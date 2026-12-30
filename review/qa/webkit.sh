cd /tmp/zerf-audit && source webkit-env && cd "$D"
export WEBKIT_PATH=/tmp/zerf-audit/pw/webkit-2336/pw_run.sh
python -u "$@"
