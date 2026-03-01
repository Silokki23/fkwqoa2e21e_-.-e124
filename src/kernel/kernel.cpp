#include "ossim/kernel.hpp"

#include <algorithm>
#include <sstream>

namespace ossim {

MemoryManager::MemoryManager(const std::size_t total_bytes)
    : total_bytes_(total_bytes), used_bytes_(0U) {}

bool MemoryManager::allocate(const std::size_t bytes) {
  if (used_bytes_ + bytes > total_bytes_) {
    return false;
  }
  used_bytes_ += bytes;
  return true;
}

void MemoryManager::free(const std::size_t bytes) {
  if (bytes > used_bytes_) {
    used_bytes_ = 0U;
    return;
  }
  used_bytes_ -= bytes;
}

std::size_t MemoryManager::total() const { return total_bytes_; }
std::size_t MemoryManager::used() const { return used_bytes_; }
std::size_t MemoryManager::free_bytes() const { return total_bytes_ - used_bytes_; }

void Scheduler::add_process(const Process& process) { processes_.push_back(process); }

void Scheduler::remove_process(const int pid) {
  processes_.erase(std::remove_if(processes_.begin(), processes_.end(),
                                  [pid](const Process& process) { return process.pid == pid; }),
                   processes_.end());
}

std::vector<Process> Scheduler::list_processes() const { return processes_; }

Kernel::Kernel() : next_pid_(1), memory_(), scheduler_() {
  scheduler_.add_process(Process{0, "init", "running", 1024U * 1024U});
  memory_.allocate(1024U * 1024U);
}

Process Kernel::create_process(const std::string& name, const std::size_t memory_bytes) {
  if (!memory_.allocate(memory_bytes)) {
    return Process{-1, name, "failed", 0U};
  }
  Process process{next_pid_++, name, "ready", memory_bytes};
  scheduler_.add_process(process);
  return process;
}

bool Kernel::terminate_process(const int pid) {
  const auto processes = scheduler_.list_processes();
  const auto it = std::find_if(processes.begin(), processes.end(),
                               [pid](const Process& process) { return process.pid == pid; });
  if (it == processes.end() || pid == 0) {
    return false;
  }
  memory_.free(it->memory_bytes);
  scheduler_.remove_process(pid);
  return true;
}

std::vector<Process> Kernel::process_list() const { return scheduler_.list_processes(); }

std::string Kernel::memory_info() const {
  std::ostringstream stream;
  stream << "total=" << memory_.total() << "B, used=" << memory_.used()
         << "B, free=" << memory_.free_bytes() << "B";
  return stream.str();
}

}  // namespace ossim
