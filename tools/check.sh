#!/bin/sh
# manifest <-> files <-> sha256 consistency.  Run from anywhere.
set -eu
cd "$(dirname "$0")/.."
fail=0
err() { echo "check: $*" >&2; fail=1; }
cols="file machine board label build_id smol68k_commit cpu mhz date sha256 status min_host notes"
[ "$(head -n1 manifest.tsv | tr "\t" " ")" = "$cols" ] || err "manifest.tsv header is not: $cols"
tail -n +2 manifest.tsv | while IFS="$(printf "\t")" read -r file machine board label bid commit cpu mhz date sha status minhost notes; do
	[ -f "$file" ] || { echo "check: $file: missing" >&2; exit 1; }
	case "$status" in tested|untested|bootstrap) ;; *) echo "check: $file: bad status $status" >&2; exit 1;; esac
	echo "$bid" | grep -Eq "^[0-9a-f]{16}$" || { echo "check: $file: bad build_id" >&2; exit 1; }
	got=$(xz -dc "$file" | sha256sum | cut -d" " -f1)
	[ "$got" = "$sha" ] || { echo "check: $file: sha256 $got, manifest says $sha" >&2; exit 1; }
	echo "$file ok"
done || fail=1
# every image is listed, every build_id/machine pair once
for f in images/*.xz; do
	grep -q "^$f	" manifest.tsv || err "$f is not in manifest.tsv"
done
dup=$(tail -n +2 manifest.tsv | cut -f2,5 | sort | uniq -d)
[ -z "$dup" ] || err "duplicate machine and build_id: $dup"
tdup=$(tail -n +2 manifest.tsv | cut -f2-4 | sort | uniq -d)
[ -z "$tdup" ] || err "more than one image for target: $tdup"
if command -v python3 >/dev/null; then python3 tools/add-image.py --check-readme || fail=1; fi
exit $fail
