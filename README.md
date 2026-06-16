## Get miniconda
```bash
mkdir -p /path/to/conda/miniconda3
wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh -O /path/to/conda/miniconda3/miniconda.sh
bash /path/to/conda/miniconda3/miniconda.sh -b -u -p /path/to/conda/miniconda3
export PATH="$HOME/miniconda/bin:$PATH"
source ~/miniconda3/bin/activate
conda init bash
```

## Create a virtual environmetn and install required packages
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
