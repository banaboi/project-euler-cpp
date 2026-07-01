function(add_euler_problem PROBLEM_NUM)
    set(source_dir "${CMAKE_SOURCE_DIR}/problems/${PROBLEM_NUM}")
    set(class_file "problem${PROBLEM_NUM}")
    set(lib_target "problem_${PROBLEM_NUM}_lib")
    set(exe_target "problem_${PROBLEM_NUM}")
    set(test_target "test_${PROBLEM_NUM}")

    if(NOT EXISTS "${source_dir}/${class_file}.hpp")
        message(FATAL_ERROR "Missing ${source_dir}/${class_file}.hpp")
    endif()

    if(NOT EXISTS "${source_dir}/${class_file}.cpp")
        message(FATAL_ERROR "Missing ${source_dir}/${class_file}.cpp")
    endif()

    if(NOT EXISTS "${source_dir}/main.cpp")
        message(FATAL_ERROR "Missing ${source_dir}/main.cpp")
    endif()

    if(NOT EXISTS "${CMAKE_SOURCE_DIR}/tests/test_${PROBLEM_NUM}.cpp")
        message(FATAL_ERROR "Missing ${CMAKE_SOURCE_DIR}/tests/test_${PROBLEM_NUM}.cpp")
    endif()

    add_library(${lib_target} STATIC "${source_dir}/${class_file}.cpp")
    target_include_directories(${lib_target} PUBLIC
        "${source_dir}"
        "${CMAKE_SOURCE_DIR}/include"
    )
    target_compile_options(${lib_target} PRIVATE
        $<$<CXX_COMPILER_ID:GNU,Clang,AppleClang>:-Wall -Wextra -Wpedantic>
    )

    add_executable(${exe_target} "${source_dir}/main.cpp")
    target_link_libraries(${exe_target} PRIVATE ${lib_target})
    set_target_properties(${exe_target} PROPERTIES
        RUNTIME_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/bin"
    )

    add_executable(${test_target} "${CMAKE_SOURCE_DIR}/tests/test_${PROBLEM_NUM}.cpp")
    target_link_libraries(${test_target} PRIVATE ${lib_target} GTest::gtest_main)
    set_target_properties(${test_target} PROPERTIES
        RUNTIME_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/bin"
    )
    gtest_discover_tests(${test_target}
        PROPERTIES LABELS "problem_${PROBLEM_NUM}"
    )
endfunction()
