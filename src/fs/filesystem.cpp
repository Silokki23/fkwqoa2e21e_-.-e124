#include "ossim/fs.hpp"

#include <algorithm>
#include <sstream>

namespace ossim {

FileSystem::FileSystem() : cwd_("/") {
  dirs_["/"] = {"home", "bin", "etc"};
  dirs_["/home"] = {"user"};
  dirs_["/home/user"] = {"readme.txt"};
  dirs_["/bin"] = {};
  dirs_["/etc"] = {};
  files_["/home/user/readme.txt"] = "Welcome to OSSim";
}

std::string FileSystem::normalize(const std::string& raw) {
  if (raw.empty()) {
    return "/";
  }

  std::vector<std::string> parts;
  std::stringstream stream(raw);
  std::string piece;
  while (std::getline(stream, piece, '/')) {
    if (piece.empty() || piece == ".") {
      continue;
    }
    if (piece == "..") {
      if (!parts.empty()) {
        parts.pop_back();
      }
      continue;
    }
    parts.push_back(piece);
  }

  std::string normalized = "/";
  for (std::size_t i = 0; i < parts.size(); ++i) {
    normalized += parts[i];
    if (i + 1U < parts.size()) {
      normalized += "/";
    }
  }
  return normalized;
}

bool FileSystem::dir_exists(const std::string& path) const {
  return dirs_.find(path) != dirs_.end();
}

std::string FileSystem::resolve(const std::string& path) const {
  if (path.empty()) {
    return cwd_;
  }
  if (path.front() == '/') {
    return normalize(path);
  }
  if (cwd_ == "/") {
    return normalize("/" + path);
  }
  return normalize(cwd_ + "/" + path);
}

bool FileSystem::mkdir(const std::string& path) {
  const auto full = resolve(path);
  if (dir_exists(full)) {
    return false;
  }
  const auto slash = full.find_last_of('/');
  const auto parent = slash == 0U ? "/" : full.substr(0, slash);
  const auto name = full.substr(slash + 1U);
  if (!dir_exists(parent) || name.empty()) {
    return false;
  }
  dirs_[full] = {};
  dirs_[parent].push_back(name);
  return true;
}

bool FileSystem::write_file(const std::string& path, const std::string& content) {
  const auto full = resolve(path);
  const auto slash = full.find_last_of('/');
  const auto parent = slash == 0U ? "/" : full.substr(0, slash);
  const auto name = full.substr(slash + 1U);
  if (!dir_exists(parent) || name.empty()) {
    return false;
  }
  const auto& entries = dirs_[parent];
  if (std::find(entries.begin(), entries.end(), name) == entries.end()) {
    dirs_[parent].push_back(name);
  }
  files_[full] = content;
  return true;
}

std::string FileSystem::read_file(const std::string& path) const {
  const auto full = resolve(path);
  const auto it = files_.find(full);
  if (it == files_.end()) {
    return "";
  }
  return it->second;
}

std::vector<std::string> FileSystem::list_dir(const std::string& path) const {
  const auto full = path.empty() ? cwd_ : resolve(path);
  const auto it = dirs_.find(full);
  if (it == dirs_.end()) {
    return {};
  }
  return it->second;
}

bool FileSystem::change_dir(const std::string& path) {
  const auto full = resolve(path);
  if (!dir_exists(full)) {
    return false;
  }
  cwd_ = full;
  return true;
}

std::string FileSystem::cwd() const { return cwd_; }

}  // namespace ossim
