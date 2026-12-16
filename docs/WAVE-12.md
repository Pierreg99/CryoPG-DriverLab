# Wave 12 / Windows read path and remaining phase gates
Reviewed exact PR #11 head abfcd5baefc1bec6ab4a6c756e0667a9d87566a3. [CI 49727459024](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49727459024) passed all nine jobs. Windows inventory in job 153185305976: {"kernelHeaderVersions":[],"x64KernelLibraryVersions":[],"msbuildOnPath":false,"msbuildFoundViaVswhere":true,"visualStudioMSBuildVersions":["18.12.12412.261"],"nativeWdkBuild":"NOT_RUN"}. MSBuild is discoverable but matching kernel headers/libraries were not found in scanned locations. No WDK installation or paid runner provisioning attempted.
## Actual changes
Existing KMDF and UMDF reference callbacks now use a shared C/C++ payload helper; cap copy by request, source length and actual output buffer capacity. Register project-local WDF interface GUID after queue creation, propagate errors. Official API: https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/wdfdevice/nf-wdfdevice-wdfdevicecreatedeviceinterface . Interface access control and PnP behavior are native gates, not inferred from source. Add one CTest (19 defined). No hardware I/O or signing bypass.
## Local evidence
Existing reconstructed Android and PE model/gate source blobs matched preceding PR tree. 20 Python gate tests passed. C++17 UBSan Android read model rebuilt, CRYO_ANDROID_MODEL_PASS, 67,081 input pairs plus four integer extremes. New Windows read helper and test compiled with cc -std=c11 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all, exit 0, CRYO_WINDOWS_READ_MODEL_PASS; also c++ -x c++ -std=c++17 -Wall -Wextra -Werror, exit 0, same marker. Each covers 2 * 129 * 129 = 33,282 input pairs plus eight explicit boundary/invalid cases and checks untouched trailing buffer. Git blobs read_payload.h f1ab19ccb49d181a51872243d430f90bb8b4b216; test_read_payload.c a410c81d24183e22b5e3041b3068472aa71d86d3. Verify after commit. The WDF wrapper source and GUID registration are NOT_RUN; no full local checkout or CMake matrix execution. Native WDK, actual AOSP, signed VM and hardware tests remain BLOCKED.
## Remaining phases (nonverified)
- 1 Inventory baseline — implemented-unverified
- 2 Create feature branch — implemented-unverified
- 3 Define scope — implemented-unverified
- 4 Define threat model — implemented-unverified
- 5 Set source layout — implemented-unverified
- 7 Set Git ignore — implemented-unverified
- 8 Define agents — implemented-unverified
- 9 Create DE guide — implemented-unverified
- 10 Create EN guide — implemented-unverified
- 25 Document matching headers — implemented-unverified
- 31 Define KMDF scope — implemented-unverified
- 32 Add DriverEntry — implemented-unverified
- 33 Add device callback — implemented-unverified
- 34 Document WDK boundary — implemented-unverified
- 35 Create WDK project — implemented-unverified
- 36 Create INF — implemented-unverified
- 37 Add I/O queue — implemented-unverified
- 38 Add UMDF sample — implemented-unverified
- 39 Compile WDK project — platform-gated
- 40 Verify signed VM install — platform-gated
- 41 Define AIDL contract — implemented-unverified
- 42 Document Android boundary — implemented-unverified
- 43 Implement Android service — implemented-unverified
- 44 Configure Soong — implemented-unverified
- 45 Add SELinux/VINTF — platform-gated
- 46 Test on emulator — platform-gated
- 50 Validate MCU board — platform-gated
- 60 Validate real hardware — platform-gated
- 70 Benchmark actual devices — platform-gated
- 72 List profiles — implemented-unverified
- 90 Run hardware security review — planned
- 92 Build README cockpit — implemented-unverified
- 93 Link lab guides — implemented-unverified
- 97 Publish reviewed release — platform-gated
- 98 Sign driver packages — platform-gated
- 99 Complete platform evidence — platform-gated
- 100 Release acceptance review — platform-gated
63 prior scoped acceptances, 25 implementation artifacts pending individual acceptance, 12 open gates unchanged. Production release HOLD. No unauthorized cost, driver loading, hardware writes or automatic merge. Rollback: revert feature commit.
