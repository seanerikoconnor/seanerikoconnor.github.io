SHELL := /bin/bash # Call shell from /usr/bin/sh instead of /bin/sh. Need this so that commands pushd and popd will be found.

#========================================================================
#
# NAME
# 
#     makefile
#
# DESCRIPTION
# 
#     Makefile for UNIX systems and Windows + Cygwin for compiling 
#     and testing CRCDemo.
#
#     Build the executables by running
#
#         make
#
#     To clean up executables, object files, and archives run
#
#         make clean
#
#     To run regression tests do
#
#         make test
#
#     To create an archive bundle of source code
#
#         make archive
#
#  LEGAL
#
#     CRCDemo Version 2.1 - A Program for generating and checking CRC codes.
#     Copyright (C) 1999-2026 by Sean Erik O'Connor.  All Rights Reserved.
#
#     This program is free software: you can redistribute it and/or modify
#     it under the terms of the GNU General Public License as published by
#     the Free Software Foundation, either version 3 of the License, or
#     (at your option) any later version.
#
#     This program is distributed in the hope that it will be useful,
#     but WITHOUT ANY WARRANTY; without even the implied warranty of
#     MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#     GNU General Public License for more details.
#
#     You should have received a copy of the GNU General Public License
#     along with this program.  If not, see <http://www.gnu.org/licenses/>.
#    
#     The author's address is seanerikoconnor!AT!gmail!DOT!com
#     with the !DOT! replaced by . and the !AT! replaced by @
#
#=============================================================================

# Put this pseudo-target first so make without command line options executes it.
all: makeAllExes
 
#============================== Configuration ================================

# Find out which operating system we are running on:  macOS, Linux, etc.
UNAME := $(shell uname -s)

# macOS.  Tested on my MacBook Pro laptop mid-2015 model with Intel x86_64 architecture.
ifeq ($(UNAME), Darwin)
PLATFORM = mac
endif

# Linux.  Tested on my Ubuntu Linux system running on my Cyperpower PC with a 64-bit AMD CPU.
ifeq ($(UNAME), Linux)
PLATFORM = linux
endif

# Cygwin.  For cygwin 2.2 64-bit on Windows 10 64-bit.  Not tested.  From https://en.wikipedia.org/wiki/Uname
ifeq ($(UNAME), CYGWIN_NT-10.0)
PLATFORM = cygwin
endif

# Default platform is macOS
ifndef PLATFORM
PLATFORM = mac
endif




#============================== Compile and Link Flags =======================

# Select on = optimized code for speed.  off = compile for debugging
OPTIMIZATION = on

# Type of compiler to use.
# Mac uses the clang C++/C compiler, same as XCode.
ifeq ($(PLATFORM), mac)
CPP     = clang++
CPPLINK = clang++
CC      = clang++ -x c
CCLINK  = clang 
# Ubuntu Linux uses the gcc C++/C compiler.
else ifeq ($(PLATFORM), linux)
CPP     = g++
CPPLINK = g++
CC      = gcc -x c
CCLINK  = gcc
# Windows uses the GNU C++/C compiler.
else ifeq ($(PLATFORM), cygwin)
CPP     = g++
CPPLINK = g++
CC      = gcc
CCLINK  = gcc
endif

# Architecture (CPU type).
ifeq ($(PLATFORM), mac)
# The new MacBook Pro uses Apple Silicon CPU based on ARM.  
ARCH = -arch arm64
# If you specify x86 architecture, the executable will still run due to Apple's Rosetta 2 Intel to ARM code translation, 
# but much more slowly than if you use the native CPU architecture.
#ARCH = -arch x86_64
else ifeq ($(PLATFORM), linux)
ARCH = 
else ifeq ($(PLATFORM), cygwin)
ARCH =
endif

# Include files.
ifeq ($(PLATFORM), cygwin)
CPP_INC = -I /usr/include -I "/usr/lib/gcc/x86_64-pc-cygwin/4.9.2/include/c++"
C_INC   = -I /usr/include -I "/usr/lib/gcc/x86_64-pc-cygwin/4.9.2/include"
endif

# Compile the C++17 standard and its libraries.
ifeq ($(PLATFORM), cygwin)
CPP_OPTIONS = -std=c++17
CPP_LIBS = -L"/usr/lib" 
C_OPTIONS =
C_LIBS = -L"/usr/lib" 
else ifeq ($(PLATFORM), mac)
CPP_OPTIONS = -std=c++17 -stdlib=libc++
C_OPTIONS =
CPP_LIBS = 
C_LIBS =
else ifeq ($(PLATFORM), linux)
CPP_OPTIONS = -std=c++17 -D USE_EXPERIMENTAL_FILESYSTEM_GNU_CPP
C_OPTIONS =
CPP_LIBS = -lm -lstdc++fs 
C_LIBS = -lm -lstdc++fs
endif

# Use the highest optimization level unless weird stuff happens.
ifeq ($(OPTIMIZATION), on)
CPP_DEBUG_FLAGS = -O3
else
CPP_DEBUG_FLAGS = -g3 \
	-D DEBUG_PP_POLYNOMIAL \
	-D DEBUG_PP_PARSER \
	-D DEBUG_PP_PRIMALITY_TESTING \
	-D DEBUG_PP_FACTOR \
	-D DEBUG_PP_ARITH \
	-D DEBUG_PP_BIGINT \
	-D DEBUG_PP_FORCE_UNIT_TEST_FAIL
#-D DEBUG_PP_FORCE_MEMORY_OVERLOAD
endif

# Gather all C++ and C flags together.
CPP_FLAGS = $(ARCH) $(CPP_DEBUG_FLAGS) $(CPP_INC) $(CPP_OPTIONS)
C_FLAGS   = $(ARCH) $(C_DEBUG_FLAGS)   $(C_INC) $) $(C_OPTIONS)

# Link flags.
ifeq ($(PLATFORM), mac)
LFLAGS = $(ARCH)
else ifeq ($(PLATFORM), linux)
LFLAGS =
endif


#============================== Root directories =============================

# Source file root directories.
CPP_SRC_DIR = ../SourceCode

# Object file root directories.
CPP_OBJ_DIR = Bin

# Executable file root directories.
CPP_BIN_DIR = Bin

#============================== List of Files ================================

# Object files.
CPP_OBJ  		= $(CPP_OBJ_DIR)/shiftRegister.o \
	 	      	  $(CPP_OBJ_DIR)/crcCode.o

# Main program object files.
CPP_OBJ_MAIN 	= $(CPP_OBJ_DIR)/testCRC.o

# Main program executables.
CPP_BIN_MAIN		= $(CPP_BIN_DIR)/testCRC.exe

# Archive of source code and build scripts.
CPP_C_ARCHIVE = CRCDemo.tar.gz

#============================== Implicit Rules ===============================

# Link all object files to executables.
$(CPP_BIN_MAIN): $(CPP_OBJ_MAIN) $(CPP_OBJ)
	$(CPP) $(LFLAGS) $(CPP_OBJ_MAIN) $(CPP_OBJ) -o $(CPP_BIN_MAIN) $(CPP_LIBS)


# C++ and C source file compilation to object files.
$(CPP_BIN_DIR)/%.o : $(CPP_SRC_DIR)/%.cpp
	$(CPP) -c $(CPP_FLAGS) $(CPP_INC) $< -o $@

# List of all file.o : file.h dependencies.
crcCode.o: crcCode.cpp crcCode.h
shiftRegister.o: shiftRegister.c crcCode.h
testCRC.o: testCRC.cpp crcCode.h

#============================== Targets ======================================

# Make all the executables.
makeAllExes: $(CPP_BIN_MAIN)

help:
	@echo Makefile for MAC OS, Ubuntu Linux Unix systems and Windows/Cygwin for generating and checking CRC codes.
	@echo "Build the executables by running"
	@echo "    make"
	@echo "To remove executables, object files and archive file run"
	@echo "    make clean"
	@echo "To run regression tests do"
	@echo "    make test"
	@echo "To create an archive bundle of the source code and scripts run"
	@echo "    make archive"

# Test against known good results.
#     @ in front of the shell command line prevents it from being printed to the console as make runs.
#     - in front of the tells make to ignore a non-zero return code from a shell command.
#     Use sed to remove version and copyright lines which would make the comparision fail every time we change versions.
test: $(CPP_BIN_MAIN)
	@echo "Running automated tests for CRCDemo."
	-@$(CPP_BIN_MAIN) | sed -e "s/CRCDemo Version[ ]*[0-9]*\.[0-9]*//" | sed -e "/Copyright.*/d"  > test.txt
	diff test.txt knownGood.txt
	-@echo "Done!"

# Remove all C and C++ object files, executables and archive.
#     - in front of the tells make to ignore a non-zero return code from a shell command.  So we don't stop if any files are missing.
#     @ in front of the shell command line prevents it from being printed to the console as make runs.
clean:
	-@echo "Cleaning up object files and executables"
	-rm $(CPP_OBJ) $(CPP_OBJ_MAIN) $(CPP_BIN_MAIN) 
	-rm $(CPP_C_ARCHIVE)
	-rm test.txt

# Archive the source code and build scripts. 
#    -Clean up all object files and executables first. 
#    -Create one *.tar.gz bundle for all the source code. 
#    -Exclude .git repository files and all the XCode files.
#    -Make executes each command in a separate shell, so pushd and popd wouldn't take effect if they were on separate lines.
#    -Make the single line look prettier by escaping the newlines.
#    -Why pushd?  Because tar won't compress correctly if I call tar in the Project/Build directory and tell tar to use 
#     the directory ../../Project.  So I pushd to the PrimitivePolynomials dir, call tar with Project dir and 
#     copy the archive down to Build/Project.
archive: clean
	-@echo "Creating an archive of all source code and build scripts in the /Build directory"
	-pushd ../.. ;\
    tar --exclude=".git" -czvf $(CPP_C_ARCHIVE) Project ;\
    mv $(CPP_C_ARCHIVE) Project/Build/$(CPP_C_ARCHIVE) ;\
    popd
