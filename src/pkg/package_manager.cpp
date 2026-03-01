#include "ossim/package_manager.hpp"

#include <algorithm>

namespace ossim {

PackageManager::PackageManager() : installed_packages_{"coreutils", "net-tools"} {}

std::vector<std::string> PackageManager::installed() const { return installed_packages_; }

bool PackageManager::install(const std::string& package_name) {
  if (std::find(installed_packages_.begin(), installed_packages_.end(), package_name) !=
      installed_packages_.end()) {
    return false;
  }
  installed_packages_.push_back(package_name);
  return true;
}

}  // namespace ossim
