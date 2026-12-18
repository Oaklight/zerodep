#!/usr/bin/env bash
# The E2 bundle is a sibling of work, never part of the locked suite/deploy trees.
set -euo pipefail
root=/root/zerodep-phase-c.Jx2Lxgfd
bundle=$(dirname "$(realpath "$0")")
[[ $(uname -n) == monolith && $bundle == "$root/e2" ]]
cd "$root"
sha256sum -c FREEZE.sha256 >/dev/null
(cd "$bundle" && sha256sum -c E2.sha256 >/dev/null)
mkdir -p work/e2-runs
run=$(mktemp -d "$root/work/e2-runs/attempt-XXXXXXXXXX")
printf 'E2 attempt: %s\n' "$run"
date -u --iso-8601=ns >"$run/start-utc.txt"
./launch.sh idle >"$run/initial-idle.log" 2>&1 || {
	printf 'BLOCKED: %s/initial-idle.log\n' "$run" >&2
	exit 1
}
mkdir -p "$run"/{tmp,home,cache}
exec unshare --mount --net --propagation private env -i PATH="$root/work/env/bin:/usr/bin" HOME="$run/home" TMPDIR="$run/tmp" XDG_CACHE_HOME="$run/cache" PYTHONHASHSEED=46271 PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 TZ=UTC LC_ALL=C.UTF-8 HOST_NET_INO="$(stat -Lc %i /proc/self/ns/net)" PHASE_SANDBOX=1 bash -eu -c '
root=$1; bundle=$2; run=$3
ip link set lo up; mount --bind "$run/tmp" /tmp
rights=write-file,remove-dir,remove-file,make-dir,make-reg,make-sock,make-fifo,make-sym,refer,truncate
exec setpriv --no-new-privs --bounding-set=-all --landlock-access "fs:$rights" --landlock-rule "path-beneath:$rights:$root/work" --landlock-rule "path-beneath:write-file:/dev/null" "$root/work/env/bin/python" -IB "$bundle/controller.py" "$run"
' _ "$root" "$bundle" "$run"
