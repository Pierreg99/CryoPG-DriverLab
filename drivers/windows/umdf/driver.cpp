#include <windows.h>
#include <wdf.h>
extern "C" DRIVER_INITIALIZE DriverEntry;
EVT_WDF_DRIVER_DEVICE_ADD CryoAdd;
EVT_WDF_IO_QUEUE_IO_READ CryoRead;
VOID CryoRead(WDFQUEUE queue,WDFREQUEST request,size_t length){
    UNREFERENCED_PARAMETER(queue);
    const char message[]="CryoPG UMDF virtual device\n";
    size_t n=length<sizeof(message)-1?length:sizeof(message)-1;
    PVOID buffer=nullptr;
    if(!n){WdfRequestCompleteWithInformation(request,STATUS_SUCCESS,0);return;}
    NTSTATUS status=WdfRequestRetrieveOutputBuffer(request,n,&buffer,nullptr);
    if(NT_SUCCESS(status)) CopyMemory(buffer,message,n);
    WdfRequestCompleteWithInformation(request,status,NT_SUCCESS(status)?n:0);
}
NTSTATUS CryoAdd(WDFDRIVER driver,PWDFDEVICE_INIT init){
    UNREFERENCED_PARAMETER(driver);
    WDFDEVICE device;
    WDF_IO_QUEUE_CONFIG config;
    NTSTATUS status=WdfDeviceCreate(&init,WDF_NO_OBJECT_ATTRIBUTES,&device);
    if(!NT_SUCCESS(status))return status;
    WDF_IO_QUEUE_CONFIG_INIT_DEFAULT_QUEUE(&config,WdfIoQueueDispatchSequential);
    config.EvtIoRead=CryoRead;
    return WdfIoQueueCreate(device,&config,WDF_NO_OBJECT_ATTRIBUTES,WDF_NO_HANDLE);
}
extern "C" NTSTATUS DriverEntry(PDRIVER_OBJECT object,PUNICODE_STRING registry){
    WDF_DRIVER_CONFIG config;
    WDF_DRIVER_CONFIG_INIT(&config,CryoAdd);
    return WdfDriverCreate(object,registry,WDF_NO_OBJECT_ATTRIBUTES,&config,WDF_NO_HANDLE);
}
