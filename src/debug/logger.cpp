#include "ossim/logger.hpp"

namespace ossim {

void Logger::info(const std::string& message) { entries_.push_back("INFO: " + message); }

std::vector<std::string> Logger::entries() const { return entries_; }

}  // namespace ossim
