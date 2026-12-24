#!/usr/bin/env bash
# Fetch Intel S2600WF packages from the Internet Archive and verify them.
# Usage: ./fetch.sh [check]
set -u
cd "$(dirname "$0")" || exit 1
mkdir -p files
bad=0
sha1() { if command -v sha1sum >/dev/null; then sha1sum "$1"; else shasum -a 1 "$1"; fi | cut -c1-40 | tr a-f A-F; }
while read -r ver sum stamp url; do
  case "$ver" in ''|'#'*) continue ;; esac
  f="files/$(basename "$url" | sed 's/%20//g')"
  if [ ! -f "$f" ] && [ "${1:-}" != check ]; then
    echo "fetching $ver"
    if curl -fL --retry 4 --retry-delay 10 -o "$f.part" "https://web.archive.org/web/${stamp}id_/$url"; then
      mv "$f.part" "$f"
    else
      rm -f "$f.part"
    fi
    sleep 3
  fi
  if [ ! -f "$f" ]; then echo "MISSING   $ver"; bad=1
  elif [ "$(sha1 "$f")" = "$sum" ]; then echo "OK        $ver"
  else echo "BAD FILE  $ver  do not use $f"; bad=1; fi
done < sources.txt
exit $bad
