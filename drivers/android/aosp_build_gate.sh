#!/usr/bin/env bash
# Explicit opt-in build against an already provisioned, trusted AOSP tree.
set -euo pipefail
if [[ $# != 4 || ( "$1" != --check-only && "$1" != --build ) ]]; then
  echo 'usage: bash aosp_build_gate.sh --check-only|--build AOSP_ROOT LUNCH_TARGET MODULE_RELATIVE_DIR' >&2
  exit 2
fi
mode=$1
root=$(realpath -e -- "$2")
target=$3
[[ "$target" =~ ^[A-Za-z0-9_]+(-[A-Za-z0-9_]+){1,2}$ ]] || { echo 'invalid lunch target' >&2; exit 2; }
[[ "$4" != /* ]] || { echo 'module path must be relative' >&2; exit 2; }
module=$(realpath -e -- "$root/$4")
[[ "$module" == "$root/"* && -f "$root/build/envsetup.sh" ]] || { echo 'invalid AOSP layout' >&2; exit 2; }
source_dir=$(cd -- "$(dirname -- "$0")" && pwd -P)
for path in Android.bp service.cpp client_smoke.cpp read_model.h aidl/dev/cryopg/driverlab/IVirtualDevice.aidl; do
  resolved=$(realpath -e -- "$module/$path")
  [[ "$resolved" == "$module/"* ]] || { echo 'module file escapes directory' >&2; exit 2; }
  cmp -s -- "$source_dir/$path" "$resolved" || { echo "source mismatch: $path" >&2; exit 2; }
done
printf 'CRYO_AOSP_PREFLIGHT_PASS\n'
[[ "$mode" == --build ]] || exit 0
# AOSP envsetup may reference unset variables. Only source a trusted tree.
cd -- "$root"
set +u
source build/envsetup.sh
lunch "$target"
marker=$(mktemp)
trap 'rm -f -- "$marker"' EXIT
m -j2 cryopg-virtual-device-lab cryopg-virtual-device-smoke
arch=$(get_build_var TARGET_ARCH)
case "$arch" in
  arm64) machine='AArch64' ;;
  x86_64) machine='Advanced Micro Devices X86-64' ;;
  *) echo "unsupported target architecture: $arch" >&2; exit 2 ;;
esac
set -u
out=$(realpath -e -- "${ANDROID_PRODUCT_OUT:?missing product output}")
# No installation or flashing. Verify only the target build outputs.
for name in cryopg-virtual-device-lab cryopg-virtual-device-smoke; do
  binary="$out/system/bin/$name"
  [[ -f "$binary" && -s "$binary" && ! -L "$binary" && "$binary" -nt "$marker" ]] || { echo "missing, stale or symlinked binary: $name" >&2; exit 2; }
  resolved=$(realpath -e -- "$binary")
  [[ "$resolved" == "$out/system/bin/"* ]] || { echo "output escapes product directory: $name" >&2; exit 2; }
  LC_ALL=C readelf -h "$binary" | grep -E "Machine:.*$machine" >/dev/null
  sha256sum -- "$binary"
done
printf 'CRYO_AOSP_BUILD_PASS\n'
