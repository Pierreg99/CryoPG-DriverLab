#include <aidl/dev/cryopg/driverlab/BnVirtualDevice.h>
#include <android/binder_manager.h>
#include <android/binder_process.h>
#include "read_model.h"
#include <cstdint>
#include <vector>
using aidl::dev::cryopg::driverlab::BnVirtualDevice;
class LabDevice final : public BnVirtualDevice {
 public:
    ndk::ScopedAStatus getCapacity(int32_t* out) override {
        *out=cryo_android::capacity;return ndk::ScopedAStatus::ok();
    }
    ndk::ScopedAStatus read(int32_t offset,int32_t length,std::vector<uint8_t>*out) override {
        if(!out || !cryo_android::read(offset,length,*out))
            return ndk::ScopedAStatus::fromExceptionCode(EX_ILLEGAL_ARGUMENT);
        return ndk::ScopedAStatus::ok();
    }
};
int main(){
    ABinderProcess_setThreadPoolMaxThreadCount(1);
    auto service=ndk::SharedRefBase::make<LabDevice>();
    if(AServiceManager_addService(service->asBinder().get(),"dev.cryopg.driverlab.IVirtualDevice/lab")!=STATUS_OK)return 1;
    ABinderProcess_joinThreadPool();return 1;
}
