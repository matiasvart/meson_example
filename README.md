```bash
pip install f90wrap meson gfortran numpy
meson setup builddir
meson compile -C builddir
meson install -C builddir
```
