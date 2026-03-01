#include "ossim/io.hpp"

#include <iostream>

namespace ossim {

void Display::print_line(const std::string& text) const { std::cout << text << '\n'; }

std::string Keyboard::read_line() const {
  std::string line;
  std::getline(std::cin, line);
  return line;
}

}  // namespace ossim
