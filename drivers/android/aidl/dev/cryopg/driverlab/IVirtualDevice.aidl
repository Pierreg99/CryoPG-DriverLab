package dev.cryopg.driverlab;
interface IVirtualDevice {
    int getCapacity();
    byte[] read(int offset, int length);
}
