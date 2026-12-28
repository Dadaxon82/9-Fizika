#!/bin/bash
# Bitta mavzuni yig‘ish va tez tekshirish: tools/mavzu.sh 1.3 [sahnalar…]
cd "$(dirname "$0")/.." && python3 gen/build.py . | tail -1; k=${1/./-}; MAVZU=$k node --test --experimental-strip-types tests/mavzular.test.ts 2>&1 | grep -E "^ok |^not|error: |  [a-zA-Z0-9].*:.*$k" | head -5; timeout 110 python3 tools/kadrlar.py "$@" 2>&1 | tail -4
pgrep -f "bash tools/navbat.sh" >/dev/null || (setsid nohup bash tools/navbat.sh >/dev/null 2>&1 < /dev/null &)
