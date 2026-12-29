export BLENDER_USER_CONFIG="$PWD/blender" BLENDER_USER_RESOURCES="$PWD/blender"
mkdir -p "$BLENDER_USER_CONFIG"
blender -b -t 3 -noaudio -P models.py -- "$@" > "$1-$2.log" 2>&1
tail -7 "$1-$2.log"
