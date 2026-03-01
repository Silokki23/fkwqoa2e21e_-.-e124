#include "ossim/shell.hpp"

#include <iostream>
#include <sstream>

namespace ossim {

Shell::Shell(Kernel& kernel, FileSystem& filesystem, NetworkStack& network, PackageManager& packages,
             Logger& logger, const Display& display, const Keyboard& keyboard, const TextUI& ui)
    : kernel_(kernel),
      filesystem_(filesystem),
      network_(network),
      packages_(packages),
      logger_(logger),
      display_(display),
      keyboard_(keyboard),
      ui_(ui) {}

void Shell::boot() {
  display_.print_line("OSSim boot sequence complete. Type 'help' for commands.");
  while (true) {
    std::cout << ui_.prompt(filesystem_.cwd());
    const auto line = keyboard_.read_line();
    if (!execute(line)) {
      break;
    }
  }
}

void Shell::print_help() const {
  display_.print_line("Commands: help, ls, cd <dir>, cat <file>, echo <msg>, run <module>, memoryinfo, "
                      "processlist, netstatus, pkglist, logs, exit");
}

bool Shell::execute(const std::string& command_line) {
  std::istringstream stream(command_line);
  std::string command;
  stream >> command;

  if (command.empty()) {
    return true;
  }

  if (command == "exit") {
    return false;
  }
  if (command == "help") {
    print_help();
    return true;
  }
  if (command == "ls") {
    const auto entries = filesystem_.list_dir("");
    std::string line;
    for (const auto& entry : entries) {
      line += entry + " ";
    }
    display_.print_line(line.empty() ? "(empty)" : line);
    return true;
  }
  if (command == "cd") {
    std::string target;
    stream >> target;
    display_.print_line(filesystem_.change_dir(target) ? "ok" : "no such directory");
    return true;
  }
  if (command == "cat") {
    std::string file;
    stream >> file;
    const auto content = filesystem_.read_file(file);
    display_.print_line(content.empty() ? "file not found" : content);
    return true;
  }
  if (command == "echo") {
    std::string content;
    std::getline(stream, content);
    if (!content.empty() && content.front() == ' ') {
      content.erase(content.begin());
    }
    display_.print_line(content);
    return true;
  }
  if (command == "run") {
    std::string module;
    stream >> module;
    const auto proc = kernel_.create_process(module, 1024U * 256U);
    if (proc.pid < 0) {
      display_.print_line("failed to run module");
      return true;
    }
    logger_.info("started module " + module + " pid=" + std::to_string(proc.pid));
    display_.print_line("running " + module + " as pid " + std::to_string(proc.pid));
    return true;
  }
  if (command == "memoryinfo") {
    display_.print_line(kernel_.memory_info());
    return true;
  }
  if (command == "processlist") {
    for (const auto& process : kernel_.process_list()) {
      display_.print_line(std::to_string(process.pid) + " " + process.name + " " + process.state);
    }
    return true;
  }
  if (command == "netstatus") {
    display_.print_line(network_.status());
    return true;
  }
  if (command == "pkglist") {
    for (const auto& item : packages_.installed()) {
      display_.print_line(item);
    }
    return true;
  }
  if (command == "logs") {
    for (const auto& entry : logger_.entries()) {
      display_.print_line(entry);
    }
    return true;
  }

  display_.print_line("unknown command: " + command);
  return true;
}

}  // namespace ossim
