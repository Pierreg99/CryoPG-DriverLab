#include <ntddk.h>
#include <wdf.h>
#include "read_payload.h"
#include "device_interface.h"
DRIVER_INITIALIZE DriverEntry;
EVT_WDF_DRIVER_DEVICE_ADD CryoDeviceAdd;
EVT_WDF_IO_QUEUE_IO_READ CryoRead;
EVT_WDF_IO_QUEUE_IO_WRITE CryoDenyWrite;
EVT_WDF_IO_QUEUE_IO_DEVICE_CONTROL CryoDenyControl;
VOID CryoDenyWrite(WDFQUEUE queue,WDFREQUEST request,size_t length)
{
    UNREFERENCED_PARAMETER(queue);
    UNREFERENCED_PARAMETER(length);
    WdfRequestCompleteWithInformation(request,STATUS_ACCESS_DENIED,0);
}
VOID CryoDenyControl(WDFQUEUE queue,WDFREQUEST request,size_t outputLength,size_t inputLength,ULONG code)
{
    UNREFERENCED_PARAMETER(queue);
    UNREFERENCED_PARAMETER(outputLength);
    UNREFERENCED_PARAMETER(inputLength);
    UNREFERENCED_PARAMETER(code);
    WdfRequestCompleteWithInformation(request,STATUS_INVALID_DEVICE_REQUEST,0);
}
VOID CryoRead(WDFQUEUE queue,WDFREQUEST request,size_t length)
{
    static const char message[]=CRYO_KMDF_MESSAGE;
    PVOID buffer; size_t capacity=0; size_t n=cryo_read_size(length,sizeof(message)-1);
    UNREFERENCED_PARAMETER(queue);
    if(!n){WdfRequestCompleteWithInformation(request,STATUS_SUCCESS,0);return;}
    NTSTATUS status=WdfRequestRetrieveOutputBuffer(request,n,&buffer,&capacity);
    if(NT_SUCCESS(status) && cryo_read_copy(buffer,capacity,message,sizeof(message)-1,n)!=n)
        status=STATUS_INVALID_BUFFER_SIZE;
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
    queue.EvtIoWrite=CryoDenyWrite;
    queue.EvtIoDeviceControl=CryoDenyControl;
    status=WdfIoQueueCreate(device,&queue,WDF_NO_OBJECT_ATTRIBUTES,WDF_NO_HANDLE);
    if(!NT_SUCCESS(status))return status;
    return WdfDeviceCreateDeviceInterface(device,&GUID_DEVINTERFACE_CRYOLAB,NULL);
}
NTSTATUS DriverEntry(PDRIVER_OBJECT object,PUNICODE_STRING registry)
{
    WDF_DRIVER_CONFIG config;
    WDF_DRIVER_CONFIG_INIT(&config,CryoDeviceAdd);
    return WdfDriverCreate(object,registry,WDF_NO_OBJECT_ATTRIBUTES,&config,WDF_NO_HANDLE);
}
