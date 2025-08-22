# generated from ament/cmake/core/templates/nameConfig.cmake.in

# prevent multiple inclusion
if(_launch_husky_CONFIG_INCLUDED)
  # ensure to keep the found flag the same
  if(NOT DEFINED launch_husky_FOUND)
    # explicitly set it to FALSE, otherwise CMake will set it to TRUE
    set(launch_husky_FOUND FALSE)
  elseif(NOT launch_husky_FOUND)
    # use separate condition to avoid uninitialized variable warning
    set(launch_husky_FOUND FALSE)
  endif()
  return()
endif()
set(_launch_husky_CONFIG_INCLUDED TRUE)

# output package information
if(NOT launch_husky_FIND_QUIETLY)
  message(STATUS "Found launch_husky: 0.0.0 (${launch_husky_DIR})")
endif()

# warn when using a deprecated package
if(NOT "" STREQUAL "")
  set(_msg "Package 'launch_husky' is deprecated")
  # append custom deprecation text if available
  if(NOT "" STREQUAL "TRUE")
    set(_msg "${_msg} ()")
  endif()
  # optionally quiet the deprecation message
  if(NOT launch_husky_DEPRECATED_QUIET)
    message(DEPRECATION "${_msg}")
  endif()
endif()

# flag package as ament-based to distinguish it after being find_package()-ed
set(launch_husky_FOUND_AMENT_PACKAGE TRUE)

# include all config extra files
set(_extras "")
foreach(_extra ${_extras})
  include("${launch_husky_DIR}/${_extra}")
endforeach()
