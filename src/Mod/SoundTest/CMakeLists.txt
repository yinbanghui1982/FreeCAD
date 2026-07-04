if(NOT BUILD_GUI)
    return()
endif()

find_package(Qt6 COMPONENTS Core Gui Widgets PrintSupport Charts SerialPort Network REQUIRED)

if(BUILD_GUI)
    include_directories(
        SYSTEM
        ${Boost_INCLUDE_DIRS}
        ${COIN3D_INCLUDE_DIRS}
        ${ZLIB_INCLUDE_DIR}
        ${QT_INCLUDE_DIR}
        ${PYTHON_INCLUDE_DIRS}
        ${XercesC_INCLUDE_DIRS}
    )
else()
    include_directories(
        SYSTEM
        ${Boost_INCLUDE_DIRS}
        ${ZLIB_INCLUDE_DIR}
        ${QT_INCLUDE_DIR}
        ${PYTHON_INCLUDE_DIRS}
        ${XercesC_INCLUDE_DIRS}
    )
endif()

set(SoundTestGuiPy_UIC_SRCS
    WidgetSoundTest.ui
)

set(SoundTestGuiPy_SRCS
    ${SoundTestGuiPy_UIC_SRCS}
    analysis.cpp
    calibration.cpp
    config.cpp
    corr.cpp
    device.cpp
    inputdata.cpp
    iputils.cpp
    SoundTestView.cpp
    SoundTestGuiPy.cpp
    WidgetSoundTest.cpp
    oscilloscope.cpp
    oscilloscopeethenet.cpp
    oscilloscopeplot.cpp
    plotutils.cpp
    write_data_file.cpp
    libtdms-gpl-0.5/src/TdmsChannel.cpp
    libtdms-gpl-0.5/src/TdmsGroup.cpp
    libtdms-gpl-0.5/src/TdmsLeadIn.cpp
    libtdms-gpl-0.5/src/TdmsMetaData.cpp
    libtdms-gpl-0.5/src/TdmsObject.cpp
    libtdms-gpl-0.5/src/TdmsParser.cpp
    libtdms-gpl-0.5/src/TdmsSegment.cpp
)

add_library(SoundTestGuiPy SHARED ${SoundTestGuiPy_SRCS})

target_link_libraries(SoundTestGuiPy
    FreeCADGui
    Qt6::Core
    Qt6::Gui
    Qt6::Widgets
    Qt6::PrintSupport
    Qt6::Charts
    Qt6::SerialPort
    Qt6::Network
    "${CMAKE_CURRENT_SOURCE_DIR}/matlab_files/codegen/dll/onethird/onethird.lib"
    "${CMAKE_CURRENT_SOURCE_DIR}/matlab_files/codegen/dll/daopu_analysis/daopu_analysis.lib"
    "${CMAKE_CURRENT_SOURCE_DIR}/matlab_files/codegen/dll/cpsd_analysis/cpsd_analysis.lib"
    "${CMAKE_CURRENT_SOURCE_DIR}/matlab_files/codegen/dll/pingpu/pingpu.lib"
    "${CMAKE_CURRENT_SOURCE_DIR}/matlab_files/codegen/dll/psd_analysis/psd_analysis.lib"
    "${CMAKE_CURRENT_SOURCE_DIR}/matlab_files/codegen/dll/time_anslysis/time_anslysis.lib"
)

if(FREECAD_WARN_ERROR)
    target_compile_warn_error(SoundTestGuiPy)
endif()

SET_BIN_DIR(SoundTestGuiPy SoundTestGui)
SET_PYTHON_PREFIX_SUFFIX(SoundTestGuiPy)

if(WIN32)
    set_target_properties(SoundTestGuiPy PROPERTIES PDB_NAME_DEBUG "SoundTestGuiPy_d")
    set_target_properties(SoundTestGuiPy PROPERTIES PDB_NAME_RELEASE "SoundTestGuiPy")
endif()

if(WIN32)
    install(TARGETS SoundTestGuiPy
        RUNTIME DESTINATION ${CMAKE_INSTALL_BINDIR}
        LIBRARY DESTINATION ${CMAKE_INSTALL_LIBDIR}
    )
else()
    install(TARGETS SoundTestGuiPy
        LIBRARY DESTINATION ${CMAKE_INSTALL_LIBDIR}
    )
endif()
