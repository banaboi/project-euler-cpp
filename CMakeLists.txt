cmake_minimum_required(VERSION 3.20)

project(project-euler-cpp VERSION 0.1.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 23)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

include(cmake/FetchGoogleTest.cmake)
include(cmake/AddEulerProblem.cmake)

enable_testing()
include(GoogleTest)

add_subdirectory(problems)
