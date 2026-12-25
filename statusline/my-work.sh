#!/usr/bin/env bash
# Claude Code status line segment for My Work: "Needs me 11 · 3 urgent", with the age
# of the counts when it is over 15 minutes. Prints nothing when the akka CLI is missing,
# the summary file is absent or unreadable. The command `akka specify mywork status
# --json` is the contract; this script only formats it.
command -v akka >/dev/null 2>&1 || exit 0
json=$(akka specify mywork status --json 2>/dev/null) || exit 0
field() { printf '%s' "$json" | sed -n "s/.*\"$1\":\([0-9]*\).*/\1/p"; }
case $json in *'"present":true'*) ;; *) exit 0 ;; esac
needs=$(field needsMe); urgent=$(field urgent); age=$(field ageSeconds)
line="Needs me ${needs:-0} · ${urgent:-0} urgent"
if [ "${age:-0}" -gt 900 ]; then
  m=$((age / 60))
  if [ "$m" -ge 1440 ]; then line="$line · $((m / 1440)) d old"
  elif [ "$m" -ge 60 ]; then line="$line · $((m / 60)) h old"
  else line="$line · $m min old"; fi
fi
printf '%s\n' "$line"
