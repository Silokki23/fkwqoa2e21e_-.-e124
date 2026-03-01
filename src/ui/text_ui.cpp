#include "ossim/ui.hpp"

namespace ossim {

std::string TextUI::prompt(const std::string& cwd) const { return "ossim:" + cwd + "$ "; }

}  // namespace ossim
