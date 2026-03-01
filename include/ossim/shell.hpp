#pragma once

#include <string>

#include "ossim/fs.hpp"
#include "ossim/io.hpp"
#include "ossim/kernel.hpp"
#include "ossim/logger.hpp"
#include "ossim/network.hpp"
#include "ossim/package_manager.hpp"
#include "ossim/ui.hpp"

namespace ossim {

class Shell {
 public:
  Shell(Kernel& kernel, FileSystem& filesystem, NetworkStack& network, PackageManager& packages,
        Logger& logger, const Display& display, const Keyboard& keyboard, const TextUI& ui);

  void boot();
  bool execute(const std::string& command_line);

 private:
  Kernel& kernel_;
  FileSystem& filesystem_;
  NetworkStack& network_;
  PackageManager& packages_;
  Logger& logger_;
  const Display& display_;
  const Keyboard& keyboard_;
  const TextUI& ui_;

  void print_help() const;
};

}  // namespace ossim
