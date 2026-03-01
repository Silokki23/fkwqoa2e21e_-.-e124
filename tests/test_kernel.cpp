#include "ossim/kernel.hpp"

#include <cassert>

int main() {
  ossim::Kernel kernel;
  const auto before = kernel.process_list().size();
  const auto process = kernel.create_process("demo", 4096U);
  assert(process.pid > 0);
  assert(kernel.process_list().size() == before + 1U);
  assert(kernel.terminate_process(process.pid));
  return 0;
}
