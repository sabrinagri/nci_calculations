import os, shutil

fragment1 = ['system1', 'system2']
fragment2 = ['molec1', 'molec2', 'molec3', 'molec4', 'molec5', 'molec6', 'molec7', 'molec8']

template = """CRYSTAL {name}.cube
LOAD {name}.cube CORE ZPSP Cu 19 N 5 C 4 Si 4 H 1 F 7
NCIPLOT
  FRAGMENT {f1}.xyz
  FRAGMENT {f2}.xyz
  NSTEP 400 400 400
  ONAME {name}
ENDNCIPLOT
WRITE {name}.cif
"""

main_dir = "nci_calculations"
os.makedirs(main_dir, exist_ok=True)

for f1 in fragment1:
    for f2 in fragment2:
        name = f'{f1}_{f2}'
        dir_path = os.path.join(main_dir, f'nci_{name}')
        os.makedirs(dir_path, exist_ok=True)
        for f in (f'{name}.cube', f'{f1}.xyz', f'{f2}.xyz'):
            shutil.copy(f, dir_path)
        with open(os.path.join(dir_path, "input.cri"), "w") as file:
            file.write(template.format(name=name, f1=f1, f2=f2))
