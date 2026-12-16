#include "read_model.h"
#include <algorithm>
#include <cstdio>
#include <limits>
#define CHECK(x) do { if (!(x)) { std::fprintf(stderr,"line %d: %s\n",__LINE__,#x); return 1; } } while (0)
int main() {
    std::vector<std::uint8_t> bytes;
    for (std::int32_t offset=-1; offset<=257; ++offset) {
        for (std::int32_t length=-1; length<=257; ++length) {
            bytes.assign(3,0xA5);
            const bool valid=offset>=0 && length>=0 && static_cast<std::int64_t>(offset)+length<=256;
            CHECK(cryo_android::read(offset,length,bytes)==valid);
            if (valid) {
                CHECK(bytes.size()==static_cast<std::size_t>(length));
                CHECK(std::all_of(bytes.begin(),bytes.end(),[](std::uint8_t v){return v==0;}));
            } else {
                CHECK(bytes==std::vector<std::uint8_t>(3,0xA5));
            }
        }
    }
    CHECK(!cryo_android::read(std::numeric_limits<std::int32_t>::min(),1,bytes));
    CHECK(!cryo_android::read(1,std::numeric_limits<std::int32_t>::max(),bytes));
    CHECK(!cryo_android::read(std::numeric_limits<std::int32_t>::max(),0,bytes));
    CHECK(!cryo_android::read(0,std::numeric_limits<std::int32_t>::min(),bytes));
    std::puts("CRYO_ANDROID_MODEL_PASS");
    return 0;
}
