// Explicit AOSP emulator client. Never starts or installs a service.
#include <aidl/dev/cryopg/driverlab/IVirtualDevice.h>
#include <android/binder_manager.h>
#include <android/binder_status.h>
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <vector>
using aidl::dev::cryopg::driverlab::IVirtualDevice;
int main() {
    ndk::SpAIBinder binder(AServiceManager_checkService("dev.cryopg.driverlab.IVirtualDevice/lab"));
    if (!binder.get()) { std::fputs("service unavailable\n", stderr); return 1; }
    auto device = IVirtualDevice::fromBinder(binder);
    if (!device) return 2;
    int32_t capacity=0;
    if (!device->getCapacity(&capacity).isOk() || capacity!=256) return 3;
    std::vector<uint8_t> bytes;
    if (!device->read(0,256,&bytes).isOk() || bytes.size()!=256 ||
        !std::all_of(bytes.begin(),bytes.end(),[](uint8_t v){return v==0;})) return 4;
    if (!device->read(256,0,&bytes).isOk() || !bytes.empty()) return 5;
    for (const auto offset : {-1,257}) {
        if (device->read(offset,1,&bytes).getExceptionCode()!=EX_ILLEGAL_ARGUMENT) return 6;
    }
    if (device->read(255,2,&bytes).getExceptionCode()!=EX_ILLEGAL_ARGUMENT ||
        device->read(0,-1,&bytes).getExceptionCode()!=EX_ILLEGAL_ARGUMENT) return 7;
    std::puts("CRYO_BINDER_PASS");
    return 0;
}
