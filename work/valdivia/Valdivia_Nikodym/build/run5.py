import sys,importlib
sys.path.insert(0,'/home/claude/s'); sys.path.insert(0,'/home/claude/s/p')
from fw import Doc
d=Doc('/home/claude/v5/base_v4.tex')
for name in sys.argv[2:]:
    importlib.import_module(name).apply(d); print('ok',name,len(d.changed()))
open(sys.argv[1],'w',encoding='utf-8').write('\n'.join(x for x in d.L if x is not None))
