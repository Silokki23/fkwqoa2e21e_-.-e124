#pragma once

#include <map>
#include <string>
#include <vector>

namespace ossim {

class FileSystem {
 public:
  FileSystem();

  bool mkdir(const std::string& path);
  bool write_file(const std::string& path, const std::string& content);
  std::string read_file(const std::string& path) const;
  std::vector<std::string> list_dir(const std::string& path) const;
  bool change_dir(const std::string& path);
  std::string cwd() const;
  std::string resolve(const std::string& path) const;

 private:
  std::map<std::string, std::string> files_;
  std::map<std::string, std::vector<std::string>> dirs_;
  std::string cwd_;

  static std::string normalize(const std::string& raw);
  bool dir_exists(const std::string& path) const;
};

}  // namespace ossim
