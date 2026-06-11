project('barca_is_better_than_real', 'c', 'fortran')

py = import('python').find_installation(
  run_command('which', 'python3', check: true).stdout().strip()
)
fc = meson.get_compiler('fortran')

# --------------------------------------------------------------------
# Query the active Python for paths at configure time
# Using site.getsitepackages()[0] ensures we always get the currently
# active Python's site-packages (e.g. conda env), not the system one.
# --------------------------------------------------------------------
ext_suffix = run_command(
  py, '-c', 'import sysconfig; print(sysconfig.get_config_var("EXT_SUFFIX"), end="")',
  check: true,
).stdout()

py_include = run_command(
  py, '-c', 'import sysconfig; print(sysconfig.get_path("include"), end="")',
  check: true,
).stdout()

numpy_include = run_command(
  py, '-c', 'import numpy; print(numpy.get_include(), end="")',
  check: true,
).stdout()

f2py_include = run_command(
  py, '-c', 'import numpy.f2py, os; print(os.path.join(os.path.dirname(numpy.f2py.__file__), "src"), end="")',
  check: true,
).stdout()

py_install_dir = run_command(
  py, '-c', 'import site; print(site.getsitepackages()[0], end="")',
  check: true,
).stdout()

f2py_f90wrap = find_program('f2py-f90wrap')
module_name  = 'barca_is_better_than_real'

# --------------------------------------------------------------------
# Build a static library from the original Fortran source.
# This compiles example_mod and generates example_mod.mod so that
# f90wrap_example.f90 (which does `use example_mod`) can compile.
# --------------------------------------------------------------------
libexample = static_library(
  'example_fortran',
  sources      : files('example.f90'),
  fortran_args : ['-O2', '-fPIC'],
  install      : false,
)

# --------------------------------------------------------------------
# Step A: f90wrap — generates the Fortran wrapper .f90 file
# --------------------------------------------------------------------
f90wrap_fortran = custom_target(
  'f90wrap_fortran',
  input   : files('example.f90'),
  output  : ['f90wrap_example.f90'],
  command : [py, '-m', 'f90wrap', '@INPUT@', '-m', module_name],
  install : false,
)

# Run f90wrap again to get the .py interface, then patch it so that
# `import _barca_is_better_than_real` becomes
# `from . import _barca_is_better_than_real`
# — required for it to work as a package submodule after install.
barca_py_patched = custom_target(
  'f90wrap_py_patched',
  input   : files('example.f90'),
  output  : [module_name + '_ext.py'],
  command : [
    py, '-c',
    'import subprocess, sys, os; subprocess.run([sys.executable, "-m", "f90wrap"] + sys.argv[2:] + ["-m", "' + module_name + '"], check=True, cwd=sys.argv[1]); src=open(os.path.join(sys.argv[1],"' + module_name + '.py")).read(); open(os.path.join(sys.argv[1],"' + module_name + '_ext.py"),"w").write(src.replace("import _' + module_name + '","from . import _' + module_name + '"))',
    '@OUTDIR@',
    '@INPUT@',
  ],
  install     : true,
  install_dir : py_install_dir / module_name,
)

# --------------------------------------------------------------------
# Step B: f2py-f90wrap — generates the C glue code
# --------------------------------------------------------------------
f2py_c = custom_target(
  'f2py_c',
  input   : [f90wrap_fortran[0]],
  output  : ['_' + module_name + 'module.c'],
  command : [
    f2py_f90wrap,
    '-m', '_' + module_name,
    '--lower',
    '@INPUT@',
    '--build-dir', '@OUTDIR@',
  ],
  install : false,
)

# --------------------------------------------------------------------
# Step C: compile everything into _barca_is_better_than_real.so
# The static lib provides example_mod.mod and the compiled object.
# We pass its build directory for -I (module files) and link against it.
# --------------------------------------------------------------------
custom_target(
  '_' + module_name + '_ext',
  input  : [
    f90wrap_fortran[0],
    f2py_c[0],
    f2py_include / 'fortranobject.c',
  ],
  output  : ['_' + module_name + ext_suffix],
  depends : [libexample],
  command : [
    'gfortran',
    '-shared', '-fPIC',
    '-I' + meson.current_build_dir() / 'libexample_fortran.a.p',
    '-I' + py_include,
    '-I' + numpy_include,
    '-I' + f2py_include,
    '@INPUT@',
    libexample.full_path(),
    '-lgfortran', '-lm',
    '-o', '@OUTPUT@',
  ],
  install     : true,
  install_dir : py_install_dir / module_name,
)

# --------------------------------------------------------------------
# Install the Python package files
# --------------------------------------------------------------------
install_data(
  '__init__.py',
  install_dir : py_install_dir / module_name,
)
