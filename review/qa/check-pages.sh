set -euo pipefail
key="$1"
work="$2"
sha=$(git -C "$work" rev-parse HEAD)
run=$(gh api "repos/zerf-az/biznes/actions/runs?head_sha=$sha" --jq '.workflow_runs[0].id')
echo "$run"
gh run watch "$run" --repo zerf-az/biznes --exit-status --interval 6 > "$key-ci-detail.log" 2>&1
gh api "repos/zerf-az/biznes/actions/runs/$run" --jq '[.head_sha,.status,.conclusion,.html_url]' |tee "$key-ci.log"
bash compare.sh "$work" > "$key-distribution.log"
cat "$key-distribution.log"
