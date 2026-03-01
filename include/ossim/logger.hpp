#pragma once

#include <string>
#include <vector>

namespace ossim {

class Logger {
 public:
  void info(const std::string& message);
  std::vector<std::string> entries() const;

 private:
  std::vector<std::string> entries_;
};

}  // namespace ossim
