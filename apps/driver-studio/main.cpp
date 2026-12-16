#include "cryo/driver.h"
#include <algorithm>
#include <array>
#include <iostream>
#include <string_view>
int main(int argc,char **argv) {
    if(argc==1 || (argc==2 && std::string_view(argv[1])=="--list")){
        for(size_t i=0;i<CRYO_PROFILE_COUNT;i++){auto p=cryo_get_profile(i); std::cout<<p->name<<" capacity="<<p->capacity<<" alignment="<<p->alignment<<"\n";}
        return 0;
    }
    if(argc!=3 || std::string_view(argv[1])!="--simulate"){std::cerr<<"Usage: driver-studio --list | --simulate PROFILE\n";return 2;}
    for(size_t i=0;i<CRYO_PROFILE_COUNT;i++){
        auto p=cryo_get_profile(i); if(std::string_view(argv[2])!=p->name) continue;
        if(!p->alignment || !p->capacity || p->capacity>CRYO_CAPACITY || p->capacity%p->alignment) return 1;
        cryo_device d{}; std::array<unsigned char,CRYO_CAPACITY> in{},out{};
        for(size_t j=0;j<p->capacity;j++) in[j]=static_cast<unsigned char>((j*31u+17u)%256u);
        out.fill(0xa5);
        if(cryo_init(&d,i)||cryo_start(&d)||cryo_write(&d,0,in.data(),p->capacity)||cryo_read(&d,0,out.data(),p->capacity)||
           !std::equal(in.begin(),in.begin()+p->capacity,out.begin())||
           !std::all_of(out.begin()+p->capacity,out.end(),[](unsigned char value){return value==0xa5;})||cryo_stop(&d)) return 1;
        std::cout<<"{\"profile\":\""<<p->name<<"\",\"mode\":\"simulation\",\"operations\":"<<d.operations<<",\"errors\":"<<d.errors<<",\"bytes_verified\":"<<p->capacity<<"}\n";return 0;
    }
    std::cerr<<"Unknown profile\n";return 2;
}
