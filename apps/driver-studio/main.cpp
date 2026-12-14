#include "cryo/driver.h"
#include <array>
#include <iostream>
#include <string_view>
int main(int argc,char **argv) {
    if(argc==1 || std::string_view(argv[1])=="--list"){
        for(size_t i=0;i<CRYO_PROFILE_COUNT;i++){auto p=cryo_get_profile(i); std::cout<<p->name<<" capacity="<<p->capacity<<" alignment="<<p->alignment<<"\n";}
        return 0;
    }
    if(argc!=3 || std::string_view(argv[1])!="--simulate"){std::cerr<<"Usage: driver-studio --list | --simulate PROFILE\n";return 2;}
    for(size_t i=0;i<CRYO_PROFILE_COUNT;i++){
        auto p=cryo_get_profile(i); if(std::string_view(argv[2])!=p->name) continue;
        cryo_device d{}; std::array<unsigned char,512> in{},out{}; in.fill(0x5a);
        if(cryo_init(&d,i)||cryo_start(&d)||cryo_write(&d,0,in.data(),p->alignment)||cryo_read(&d,0,out.data(),p->alignment)||in[0]!=out[0]||cryo_stop(&d)) return 1;
        std::cout<<"{\"profile\":\""<<p->name<<"\",\"mode\":\"simulation\",\"operations\":"<<d.operations<<",\"errors\":"<<d.errors<<"}\n";return 0;
    }
    std::cerr<<"Unknown profile\n";return 2;
}
