cmake_minimum_required(VERSION 3.16)
project(ossim LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

if(CMAKE_CXX_COMPILER_ID MATCHES "Clang|GNU")
  add_compile_options(-Wall -Wextra -Wpedantic -Werror)
endif()

include_directories(include)

add_library(ossim_core
  src/kernel/kernel.cpp
  src/fs/filesystem.cpp
  src/io/device.cpp
  src/network/network.cpp
  src/pkg/package_manager.cpp
  src/debug/logger.cpp
  src/ui/text_ui.cpp
  src/shell/shell.cpp
)

target_include_directories(ossim_core PUBLIC include)

add_executable(ossim src/main.cpp)
target_link_libraries(ossim PRIVATE ossim_core)

enable_testing()

add_executable(test_kernel tests/test_kernel.cpp)
target_link_libraries(test_kernel PRIVATE ossim_core)
add_test(NAME test_kernel COMMAND test_kernel)

add_executable(test_shell tests/test_shell.cpp)
target_link_libraries(test_shell PRIVATE ossim_core)
add_test(NAME test_shell COMMAND test_shell)
