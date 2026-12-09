#include <stdint.h>

extern "C" {
__attribute__((visibility("default"))) void __cfi_slowpath(uint64_t, void*) {}
__attribute__((visibility("default"))) void __cfi_slowpath_diag(uint64_t, void*, void*) {}
}
