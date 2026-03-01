#include "ossim/network.hpp"

namespace ossim {

std::string NetworkStack::status() const {
  return "link=up, ip=10.0.2.15, rx=12KB, tx=8KB";
}

}  // namespace ossim
