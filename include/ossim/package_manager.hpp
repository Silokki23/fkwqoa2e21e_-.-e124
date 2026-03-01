#pragma once

#include <string>
#include <vector>

namespace ossim {

class PackageManager {
 public:
  PackageManager();

  std::vector<std::string> installed() const;
  bool install(const std::string& package_name);

 private:
  std::vector<std::string> installed_packages_;
};

}  // namespace ossim
