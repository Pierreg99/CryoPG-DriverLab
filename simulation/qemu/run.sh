#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
kernel=${1:-/boot/vmlinuz-$(uname -r)}
module=${2:-drivers/linux/cryolab.ko}
test -r "$kernel"
test -r "$module"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/root"/{bin,proc,sys,dev}
cp "$(command -v busybox)" "$tmp/root/bin/busybox"
for app in sh mount cat insmod rmmod poweroff; do ln -s busybox "$tmp/root/bin/$app"; done
cp simulation/qemu/init "$tmp/root/init"; chmod 755 "$tmp/root/init"
cp "$module" "$tmp/root/cryolab.ko"
(cd "$tmp/root"; find . -print0 | cpio --null -o -H newc 2>/dev/null | gzip -c) > "$tmp/initrd.gz"
timeout 120 qemu-system-x86_64 -machine accel=tcg -cpu max -nic none -m 768 -smp 2 -no-reboot -display none -serial stdio -monitor none -kernel "$kernel" -initrd "$tmp/initrd.gz" -append 'console=ttyS0 rdinit=/init panic=1' | tee "$tmp/guest.log"
grep -q '^CRYO_QEMU_PASS' "$tmp/guest.log"
if grep -q '^CRYO_QEMU_FAIL' "$tmp/guest.log"; then exit 1; fi
