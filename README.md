```bash
conda create --name meson_example python=3.14
conda activate meson_example
pip install f90wrap meson ninja numpy
sudo apt install gfortran gcc

git clone https://github.com/matiasvart/meson_example.git

cd meson_example/
meson setup builddir
meson compile -C builddir
meson install -C builddir

python3 usage_example.py
```
