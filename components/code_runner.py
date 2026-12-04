"""
Subprocess Python & C++ execution helper for running code safely in background threads.
"""

import sys
import os
import subprocess
import tempfile
import time
import threading

class CodeRunner:
    @staticmethod
    def run_code_async(code_text: str, callback, timeout_sec: int = 5, lang: str = "python"):
        """
        Executes code_text in a subprocess asynchronously.
        Supports lang="python" or lang="cpp" / "c++".
        Calls callback(success: bool, output: str, execution_time: float) when done.
        """
        def _target():
            start_time = time.time()
            temp_dir = tempfile.mkdtemp(prefix="codenest_runner_")
            try:
                lang_clean = lang.lower().strip()
                if lang_clean in ["cpp", "c++"]:
                    # C++ Execution Flow (g++ with space-safe path resolution)
                    src_file = os.path.join(temp_dir, "program.cpp")
                    obj_file = os.path.join(temp_dir, "program.o")
                    exe_file = os.path.join(temp_dir, "program.exe")

                    with open(src_file, "w", encoding="utf-8") as f:
                        f.write(code_text)

                    # Helper for Windows Short 8.3 Path
                    def _get_short_path(long_path):
                        if sys.platform == "win32" and os.path.exists(long_path):
                            try:
                                import ctypes
                                buf = ctypes.create_unicode_buffer(500)
                                ctypes.windll.kernel32.GetShortPathNameW(long_path, buf, 500)
                                return buf.value or long_path
                            except Exception:
                                pass
                        return long_path

                    # Find compiler
                    gpp_path = None
                    try:
                        which_out = subprocess.run(["where", "g++"], capture_output=True, text=True).stdout.strip()
                        if which_out:
                            gpp_path = which_out.split("\n")[0].strip()
                    except Exception:
                        pass

                    if not gpp_path:
                        gpp_path = "g++"

                    short_gpp = _get_short_path(gpp_path)

                    # 1. Attempt Direct Compilation
                    compile_cmd = [short_gpp, "-std=c++17", "-O2", src_file, "-o", exe_file]
                    comp_proc = None
                    try:
                        comp_proc = subprocess.Popen(
                            compile_cmd,
                            stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE,
                            text=True,
                            encoding="utf-8",
                            errors="replace"
                        )
                        comp_stdout, comp_stderr = comp_proc.communicate(timeout=15)
                    except FileNotFoundError:
                        elapsed = time.time() - start_time
                        callback(False, "❌ Compilation Error: 'g++' compiler not found in system PATH.\nPlease install MinGW-w64 / GCC and ensure g++ is added to environment variables.", elapsed)
                        return
                    except subprocess.TimeoutExpired:
                        if comp_proc: comp_proc.kill()
                        elapsed = time.time() - start_time
                        callback(False, "❌ Compilation Error: g++ compilation timed out after 15 seconds.", elapsed)
                        return

                    # 2. Fallback to Compile (-c) + Direct LD Link if collect2 space bug occurs
                    if comp_proc and comp_proc.returncode != 0:
                        # Compile to .o
                        c_cmd = [short_gpp, "-std=c++17", "-O2", "-c", src_file, "-o", obj_file]
                        c_proc = subprocess.Popen(c_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace")
                        c_out, c_err = c_proc.communicate(timeout=15)
                        
                        if c_proc.returncode == 0 and os.path.exists(obj_file):
                            # Locate ld.exe and libraries in MinGW tree using short paths
                            mingw_dir = os.path.dirname(gpp_path)
                            short_mingw = _get_short_path(os.path.abspath(os.path.join(mingw_dir, "..")))
                            short_ld = _get_short_path(os.path.join(short_mingw, "x86_64-w64-mingw32", "bin", "ld.exe"))
                            short_lib = _get_short_path(os.path.join(short_mingw, "x86_64-w64-mingw32", "lib"))
                            
                            gcc_lib_base = os.path.join(short_mingw, "lib", "gcc", "x86_64-w64-mingw32")
                            short_gcc_lib = None
                            if os.path.exists(gcc_lib_base):
                                ver_dirs = os.listdir(gcc_lib_base)
                                if ver_dirs:
                                    short_gcc_lib = _get_short_path(os.path.join(gcc_lib_base, ver_dirs[0]))

                            if short_ld and os.path.exists(short_ld) and short_gcc_lib:
                                ld_cmd = [
                                    short_ld, "-m", "i386pep", "-Bdynamic", "-o", exe_file,
                                    _get_short_path(os.path.join(short_lib, "crt2.o")),
                                    _get_short_path(os.path.join(short_gcc_lib, "crtbegin.o")),
                                    "-L" + short_gcc_lib,
                                    "-L" + short_lib,
                                    "-L" + _get_short_path(os.path.join(short_mingw, "lib")),
                                    obj_file,
                                    "-lstdc++", "-lmingw32", "-lgcc_s", "-lgcc", "-lmingwex", "-lmsvcrt", "-lkernel32", "-lpthread", "-ladvapi32", "-lshell32", "-luser32",
                                    _get_short_path(os.path.join(short_gcc_lib, "crtend.o"))
                                ]
                                ld_proc = subprocess.Popen(ld_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace")
                                ld_out, ld_err = ld_proc.communicate(timeout=15)
                                if ld_proc.returncode == 0:
                                    comp_proc.returncode = 0

                        if comp_proc and comp_proc.returncode != 0:
                            elapsed = time.time() - start_time
                            err_out = comp_stderr if comp_stderr.strip() else comp_stdout
                            callback(False, f"⚠️ C++ Compilation Failed (Exit Code {comp_proc.returncode}):\n{err_out}", elapsed)
                            return

                    # 2. Run Compiled Executable
                    proc = subprocess.Popen(
                        [exe_file],
                        stdout=subprocess.PIPE,
                        stderr=subprocess.PIPE,
                        text=True,
                        encoding="utf-8",
                        errors="replace"
                    )

                    try:
                        stdout, stderr = proc.communicate(timeout=timeout_sec)
                        elapsed = time.time() - start_time
                        if proc.returncode == 0:
                            out = stdout if stdout.strip() else "Process finished with exit code 0 (No stdout output)."
                            callback(True, out, elapsed)
                        else:
                            out = f"{stderr}\nExit Code: {proc.returncode}"
                            if stdout.strip():
                                out = f"{stdout}\n\n[Stderr / Errors]:\n{out}"
                            callback(False, out, elapsed)
                    except subprocess.TimeoutExpired:
                        proc.kill()
                        proc.communicate()
                        elapsed = time.time() - start_time
                        callback(False, f"❌ Execution Timed Out after {timeout_sec} seconds (Infinite loop or waiting for input).", elapsed)

                else:
                    # Python Execution Flow
                    temp_file = os.path.join(temp_dir, "script.py")
                    with open(temp_file, "w", encoding="utf-8") as f:
                        f.write(code_text)

                    cmd = [sys.executable, temp_file]
                    proc = subprocess.Popen(
                        cmd,
                        stdout=subprocess.PIPE,
                        stderr=subprocess.PIPE,
                        text=True,
                        encoding="utf-8",
                        errors="replace"
                    )

                    try:
                        stdout, stderr = proc.communicate(timeout=timeout_sec)
                        elapsed = time.time() - start_time
                        if proc.returncode == 0:
                            out = stdout if stdout.strip() else "Process finished with exit code 0 (No stdout output)."
                            callback(True, out, elapsed)
                        else:
                            out = f"{stderr}\nExit Code: {proc.returncode}"
                            callback(False, out, elapsed)
                    except subprocess.TimeoutExpired:
                        proc.kill()
                        proc.communicate()
                        elapsed = time.time() - start_time
                        callback(False, f"❌ Execution Timed Out after {timeout_sec} seconds (Infinite loop detected).", elapsed)
            except Exception as e:
                elapsed = time.time() - start_time
                callback(False, f"❌ Execution Error: {str(e)}", elapsed)
            finally:
                # Clean up temporary directory
                if os.path.exists(temp_dir):
                    try:
                        for f in os.listdir(temp_dir):
                            try:
                                os.remove(os.path.join(temp_dir, f))
                            except Exception:
                                pass
                        os.rmdir(temp_dir)
                    except Exception:
                        pass

        thread = threading.Thread(target=_target, daemon=True)
        thread.start()

