#pragma once

#include <string>

namespace ossim {

class Display {
 public:
  void print_line(const std::string& text) const;
};

class Keyboard {
 public:
  std::string read_line() const;
};

}  // namespace ossim
