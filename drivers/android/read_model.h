#ifndef CRYO_ANDROID_READ_MODEL_H
#define CRYO_ANDROID_READ_MODEL_H
#include <cstddef>
#include <cstdint>
#include <vector>
namespace cryo_android {
inline constexpr std::int32_t capacity = 256;
inline bool read(std::int32_t offset, std::int32_t length, std::vector<std::uint8_t>& out) {
    if (offset < 0 || length < 0 || offset > capacity || length > capacity - offset) return false;
    out.assign(static_cast<std::size_t>(length), 0);
    return true;
}
}
#endif
