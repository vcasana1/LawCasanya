import sys, importlib; sys.path.insert(0,'/home/claude/s'); sys.path.insert(0,'/home/claude/s/p')
from fw import Doc
d=Doc('/home/claude/v4/base_v3.tex')
for name in sys.argv[2:]:
    m=importlib.import_module(name); m.apply(d); print('ok',name,len(d.changed()),'lines changed so far')
open('/home/claude/v4/work_orig_numbering.txt','w',encoding='utf-8').write('\n'.join('' if x is None else x.replace('\n',' \\n ') for x in d.L))
d.L=[x for x in d.L if x is not None]
d.save(sys.argv[1])
