#!/bin/bash
# Download continuous day files 2014-03-01..15 and StationXML for the final 17-station manifest
# (stations.txt: NET STA LOC CHA SERVICE). One request at a time. A file is kept only if the
# request succeeds and returns data; failed or empty responses are not cached.
# Run with bash: bash code/download.sh
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
R="$(dirname "$HERE")/raw"; mkdir -p "$R"
while read -r n s l c svc; do
  case "$svc" in
    earthscope) B=https://service.earthscope.org/fdsnws ;;
    geofon)     B=https://geofon.gfz.de/fdsnws ;;
    *) echo "unknown service $svc"; exit 1 ;;
  esac
  d="$R/$n.$s"; mkdir -p "$d"
  if [ ! -s "$d/resp.xml" ]; then
    curl -s -f -o "$d/resp.xml.part" "$B/station/1/query?net=$n&sta=$s&loc=$l&cha=$c&starttime=2014-03-01&endtime=2014-03-16&level=response" \
      && mv "$d/resp.xml.part" "$d/resp.xml" || echo "FAILED resp $n.$s"
  fi
  for day in $(seq -w 1 15); do
    f="$d/2014-03-$day.mseed"
    [ -s "$f" ] && continue
    nd=$(printf "%02d" $((10#$day+1)))
    code=$(curl -s -m 600 -o "$f.part" -w "%{http_code}" "$B/dataselect/1/query?net=$n&sta=$s&loc=$l&cha=$c&start=2014-03-${day}T00:00:00&end=2014-03-${nd}T00:00:00")
    if [ "$code" = 200 ] && [ -s "$f.part" ]; then mv "$f.part" "$f"; echo "$n.$s $day ok"; else echo "$n.$s $day no data (HTTP $code)"; fi
  done
done < "$HERE/stations.txt"
echo DONE
