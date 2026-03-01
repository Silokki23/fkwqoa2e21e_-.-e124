#pragma once

#include <cstddef>
#include <cstdint>
#include <string>
#include <vector>

namespace ossim {

struct Process {
  int pid;
  std::string name;
  std::string state;
  std::size_t memory_bytes;
};

class MemoryManager {
 public:
  explicit MemoryManager(std::size_t total_bytes = 1024U * 1024U * 512U);

  bool allocate(std::size_t bytes);
  void free(std::size_t bytes);
  std::size_t total() const;
  std::size_t used() const;
  std::size_t free_bytes() const;

 private:
  std::size_t total_bytes_;
  std::size_t used_bytes_;
};

class Scheduler {
 public:
  void add_process(const Process& process);
  void remove_process(int pid);
  std::vector<Process> list_processes() const;

 private:
  std::vector<Process> processes_;
};

class Kernel {
 public:
  Kernel();

  Process create_process(const std::string& name, std::size_t memory_bytes);
  bool terminate_process(int pid);
  std::vector<Process> process_list() const;
  std::string memory_info() const;

 private:
  int next_pid_;
  MemoryManager memory_;
  Scheduler scheduler_;
};

}  // namespace ossim
