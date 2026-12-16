#include "cryo/driver.h"
#include <stdio.h>
#include <string.h>
#define CHECK(x) do { if (!(x)) { fprintf(stderr, "line %d: %s\n", __LINE__, #x); return 1; } } while (0)
int main(void) {
    unsigned char input[CRYO_CAPACITY], output[CRYO_CAPACITY], before[CRYO_CAPACITY];
    size_t i,j,k;
    for (i=0;i<sizeof(input);++i) input[i]=(unsigned char)((i*13u+9u)%256u);
    for (i=0;i<CRYO_PROFILE_COUNT;++i) {
        cryo_device d;
        const cryo_profile *p=cryo_get_profile(i);
        const size_t n=p->alignment, cap=p->capacity;
        CHECK(cryo_init(&d,i)==CRYO_OK);
        CHECK(cryo_start(&d)==CRYO_OK);
        CHECK(cryo_write(&d,0,input,cap)==CRYO_OK);
        memcpy(before,d.bytes,sizeof(before));
        const size_t offsets[]={0,cap-n,cap,cap+1,SIZE_MAX};
        const size_t lengths[]={0,n,cap,cap+1,SIZE_MAX};
        for (j=0;j<5;++j) for(k=0;k<5;++k) {
            size_t o=offsets[j],len=lengths[k];
            int valid=len!=0 && o<=cap && len<=cap-o && o%n==0 && len%n==0;
            if(valid) continue;
            cryo_status expected=len==0?CRYO_INVALID:CRYO_RANGE;
            unsigned long operations=d.operations;
            memset(output,0xa5,sizeof(output));
            CHECK(cryo_read(&d,o,output,len)==expected);
            for(size_t b=0;b<sizeof(output);++b) CHECK(output[b]==0xa5);
            CHECK(cryo_write(&d,o,input,len)==expected);
            CHECK(d.operations==operations);
            CHECK(memcmp(before,d.bytes,sizeof(before))==0);
        }
        CHECK(cryo_fault(&d)==CRYO_OK);
        CHECK(cryo_write(&d,0,input,n)==CRYO_IO);
        CHECK(memcmp(before,d.bytes,sizeof(before))==0);
        CHECK(cryo_reset(&d)==CRYO_OK);
        CHECK(d.operations==0 && d.errors==0);
        CHECK(cryo_start(&d)==CRYO_OK);
        CHECK(cryo_read(&d,0,output,cap)==CRYO_OK);
        for(j=0;j<cap;++j) CHECK(output[j]==0);
        CHECK(cryo_stop(&d)==CRYO_OK);
    }
    puts("CRYO_DRIVER_BOUNDARIES_PASS: 12 profiles");
    return 0;
}
