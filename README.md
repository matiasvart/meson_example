```bash
conda create --name meson_example python=3.14
source ~/.bashrc
conda activate meson_example
pip install f90wrap meson ninja numpy
sudo apt install gfortran gcc
´´´

´´´bash
cd meson_example/
meson setup builddir
meson compile -C builddir
meson install -C builddir
```
