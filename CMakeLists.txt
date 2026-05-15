cmake_minimum_required(VERSION 3.25)
project(Dubble_Sort)

set(CMAKE_CXX_STANDARD 17)
set(PYTHON_FILE graph.py)

add_executable(Dubble_Sort main.cpp dubbleSort.h graph.py)
