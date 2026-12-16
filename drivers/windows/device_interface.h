#ifndef CRYO_WINDOWS_DEVICE_INTERFACE_H
#define CRYO_WINDOWS_DEVICE_INTERFACE_H
#include <guiddef.h>
/* Stable project-local interface class; enumerate instances rather than hardcoding a path. */
static const GUID GUID_DEVINTERFACE_CRYOLAB =
    {0x804a18b6, 0xcd0a, 0x48dd, {0xb5, 0xff, 0x5c, 0x52, 0x48, 0x03, 0x83, 0xeb}};
#endif
