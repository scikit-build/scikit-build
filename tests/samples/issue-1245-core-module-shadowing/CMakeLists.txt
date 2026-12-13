cmake_minimum_required(VERSION 3.15...3.31)
project(${SKBUILD_PROJECT_NAME} LANGUAGES NONE)

list(APPEND CMAKE_MODULE_PATH "${CMAKE_CURRENT_SOURCE_DIR}/cmake")
include(UseCython)

if(NOT PROJECT_LOCAL_USE_CYTHON)
  message(FATAL_ERROR "UseCython.cmake from scikit-build shadowed the project's own module")
endif()
