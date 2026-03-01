#pragma once

#include <string>

namespace ossim {

class TextUI {
 public:
  std::string prompt(const std::string& cwd) const;
};

}  // namespace ossim
