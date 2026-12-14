#include <ntddk.h>
#include <wdf.h>
DRIVER_INITIALIZE DriverEntry;
EVT_WDF_DRIVER_DEVICE_ADD CryoDeviceAdd;
EVT_WDF_IO_QUEUE_IO_READ CryoRead;
VOID CryoRead(WDFQUEUE queue,WDFREQUEST request,size_t length)
{
    static const char message[]="CryoPG virtual read-only device\n";
    PVOID buffer; size_t n=length<sizeof(message)-1?length:sizeof(message)-1;
    UNREFERENCED_PARAMETER(queue);
    if(!n){WdfRequestCompleteWithInformation(request,STATUS_SUCCESS,0);return;}
    NTSTATUS status=WdfRequestRetrieveOutputBuffer(request,n,&buffer,NULL);
    if(NT_SUCCESS(status)) RtlCopyMemory(buffer,message,n);
    WdfRequestCompleteWithInformation(request,status,NT_SUCCESS(status)?n:0);
}
NTSTATUS CryoDeviceAdd(WDFDRIVER driver,PWDFDEVICE_INIT init)
{
    WDFDEVICE device; WDF_IO_QUEUE_CONFIG queue;
    UNREFERENCED_PARAMETER(driver);
    WdfDeviceInitSetIoType(init,WdfDeviceIoBuffered);
    NTSTATUS status=WdfDeviceCreate(&init,WDF_NO_OBJECT_ATTRIBUTES,&device);
    if(!NT_SUCCESS(status))return status;
    WDF_IO_QUEUE_CONFIG_INIT_DEFAULT_QUEUE(&queue,WdfIoQueueDispatchSequential);
    queue.EvtIoRead=CryoRead;
    return WdfIoQueueCreate(device,&queue,WDF_NO_OBJECT_ATTRIBUTES,WDF_NO_HANDLE);
}
NTSTATUS DriverEntry(PDRIVER_OBJECT object,PUNICODE_STRING registry)
{
    WDF_DRIVER_CONFIG config;
    WDF_DRIVER_CONFIG_INIT(&config,CryoDeviceAdd);
    return WdfDriverCreate(object,registry,WDF_NO_OBJECT_ATTRIBUTES,&config,WDF_NO_HANDLE);
}
