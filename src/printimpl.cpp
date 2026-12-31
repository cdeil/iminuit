#include "printimpl.hpp"
#include "Minuit2/MnPrint.h"
#include "pybind11.hpp"
#include <exception>
#include <utility>

using ROOT::Minuit2::MnPrint;
using namespace pybind11::literals;

namespace {
// exception from print that was not raised yet
thread_local std::exception_ptr print_error;
} // namespace

void MnPrint::Impl(MnPrint::Verbosity level, const std::string& s) {
  // sys.stdout can raise, and Ctrl-C raises KeyboardInterrupt here. Minuit2 also logs
  // from destructors, where a C++ exception terminates the process. So keep the
  // exception and stop printing until raise_print_error is called.
  if (print_error) return;
  const char* label[5] = {"E ", "W ", "I ", "D ", "T "};
  const int ilevel = static_cast<int>(level);
  try {
    // one write per message, so that threads do not write into the lines of each other
    pybind11::print(label[ilevel] + s + "\n", "end"_a = "");
  } catch (...) { print_error = std::current_exception(); }
}

void raise_print_error() {
  if (print_error) std::rethrow_exception(std::exchange(print_error, nullptr));
}
