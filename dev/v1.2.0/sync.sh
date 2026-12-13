#!/usr/bin/env bash
# Copies in-progress v1.2.0 work (research, eval workspace) into dev/v1.2.0/ so it is committed and pushed.
set -eu
R=/home/user/LevelDesignSkill; D=$R/dev/v1.2.0
mkdir -p "$D"
[ -d "$R/research_notes" ] && { mkdir -p "$D/research_notes"; cp -a "$R/research_notes/." "$D/research_notes/"; }
[ -d "$R/reports" ] && { mkdir -p "$D/reports"; cp -a "$R/reports/." "$D/reports/"; }
[ -d "$R/level-design-workspace" ] && { mkdir -p "$D/workspace"; cp -a "$R/level-design-workspace/." "$D/workspace/"; find "$D/workspace" -name __pycache__ -prune -exec rm -rf {} +; }
cd "$R" && git add -A dev skills && git commit -qm "${1:-WIP v1.2.0: save progress}

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_014dAu5MJr5uoEssP5Qo33kk" || true
for i in 1 2 3 4; do git push -q -u origin claude/exciting-newton-tdnbdl && break; sleep $((2**i)); done
