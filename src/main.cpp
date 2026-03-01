#include "ossim/fs.hpp"
#include "ossim/io.hpp"
#include "ossim/kernel.hpp"
#include "ossim/logger.hpp"
#include "ossim/network.hpp"
#include "ossim/package_manager.hpp"
#include "ossim/shell.hpp"
#include "ossim/ui.hpp"

int main() {
  ossim::Kernel kernel;
  ossim::FileSystem filesystem;
  ossim::NetworkStack network;
  ossim::PackageManager packages;
  ossim::Logger logger;
  ossim::Display display;
  ossim::Keyboard keyboard;
  ossim::TextUI ui;

  ossim::Shell shell(kernel, filesystem, network, packages, logger, display, keyboard, ui);
  shell.boot();
  return 0;
}
