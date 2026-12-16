"""Read-only acceptance gate for an already provisioned AOSP emulator."""
import argparse
import re
import subprocess
import sys

CLIENTS = ("/system/bin/cryopg-virtual-device-smoke", "/vendor/bin/cryopg-virtual-device-smoke")


def run_gate(serial, fingerprint, binary=CLIENTS[0], *, runner=subprocess.run):
    if not isinstance(serial, str) or not re.fullmatch(r"emulator-[0-9]{1,6}", serial):
        raise ValueError("explicit emulator serial required")
    if not isinstance(fingerprint, str) or not 1 <= len(fingerprint) <= 512 or any(c.isspace() for c in fingerprint):
        raise ValueError("exact expected build fingerprint required")
    if binary not in CLIENTS:
        raise ValueError("unsupported smoke binary")

    def adb(*args):
        result = runner(["adb", "-s", serial, *args], capture_output=True, text=True, timeout=30, check=False)
        if result.returncode != 0:
            raise RuntimeError("adb operation failed: " + args[0])
        return result.stdout.strip()

    if adb("get-state") != "device":
        raise RuntimeError("emulator unavailable")
    if adb("shell", "getprop", "ro.kernel.qemu") != "1" and adb("shell", "getprop", "ro.boot.qemu") != "1":
        raise RuntimeError("target is not a verified emulator")
    if adb("shell", "getprop", "sys.boot_completed") != "1":
        raise RuntimeError("emulator not booted")
    if adb("shell", "getprop", "ro.build.fingerprint") != fingerprint:
        raise RuntimeError("unexpected emulator build")
    sdk = adb("shell", "getprop", "ro.build.version.sdk")
    if not sdk.isdecimal() or int(sdk) < 31:
        raise RuntimeError("Android 12 or newer required")
    if adb("shell", "getenforce") != "Enforcing":
        raise RuntimeError("SELinux must be enforcing")
    output = adb("shell", binary)
    if "CRYO_BINDER_PASS" not in output.splitlines():
        raise RuntimeError("native smoke marker absent")
    return {"serial":serial, "fingerprint":fingerprint, "sdk":int(sdk), "marker":"CRYO_BINDER_PASS"}


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--serial",required=True)
    parser.add_argument("--fingerprint",required=True)
    parser.add_argument("--binary",choices=CLIENTS,default=CLIENTS[0])
    args=parser.parse_args(argv)
    try:
        import json
        print(json.dumps(run_gate(args.serial,args.fingerprint,args.binary)))
        return 0
    except (ValueError,RuntimeError,OSError,subprocess.TimeoutExpired) as exc:
        print(str(exc),file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
