#include "cryo/driver.h"
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#define CHECK(x) do { if (!(x)) { fprintf(stderr,"failure at line %d: %s\n",__LINE__,#x); return 1; } } while(0)
int main(void) {
    uint8_t a[512],b[512]; memset(a,0xA5,sizeof(a));
    CHECK(cryo_init(NULL,0)==CRYO_INVALID);
    CHECK(cryo_get_profile(CRYO_PROFILE_COUNT)==NULL);
    for(size_t i=0;i<CRYO_PROFILE_COUNT;i++){
        cryo_device d; const cryo_profile *p=cryo_get_profile(i); size_t n=p->alignment;
        CHECK(cryo_init(&d,i)==CRYO_OK);
        CHECK(cryo_read(&d,0,b,n)==CRYO_STATE);
        CHECK(cryo_start(&d)==CRYO_OK);
        CHECK(cryo_start(&d)==CRYO_STATE);
        CHECK(cryo_write(&d,0,a,n)==CRYO_OK);
        CHECK(cryo_read(&d,0,b,n)==CRYO_OK);
        CHECK(memcmp(a,b,n)==0);
        CHECK(cryo_write(&d,SIZE_MAX,a,n)==CRYO_RANGE);
        CHECK(cryo_read(&d,p->capacity,b,n)==CRYO_RANGE);
        CHECK(cryo_read(&d,0,NULL,n)==CRYO_INVALID);
        CHECK(cryo_read(&d,0,b,0)==CRYO_INVALID);
        if(n>1) CHECK(cryo_write(&d,1,a,n)==CRYO_RANGE);
        CHECK(d.operations==2);
        CHECK(cryo_fault(&d)==CRYO_OK);
        CHECK(cryo_read(&d,0,b,n)==CRYO_IO);
        CHECK(cryo_reset(&d)==CRYO_OK);
        CHECK(cryo_start(&d)==CRYO_OK);
        CHECK(cryo_read(&d,0,b,n)==CRYO_OK);
        for(size_t j=0;j<n;j++) CHECK(b[j]==0);
        CHECK(cryo_stop(&d)==CRYO_OK);
        printf("PASS %s\n",p->name);
    }
    return 0;
}
