"""Copy only toolkit assets to an existing project. No network, no global state."""
import argparse
from pathlib import Path
import shutil, filecmp
p=argparse.ArgumentParser()
p.add_argument('--target',required=True,type=Path)
p.add_argument('--tool',choices=['codex','claude','both','generic'],default='both')
p.add_argument('--check',action='store_true')
a=p.parse_args()
root=a.target.resolve(strict=True)
src=Path(__file__).resolve().parent
if not root.is_dir() or root==src: p.error('Select a separate project directory')
dirs={'both':['.agents/skills','.claude/skills'],'codex':['.agents/skills'],'claude':['.claude/skills'],'generic':['docs/ux-playbook/skills']}
pairs=[(src/d,root/'docs/ux-playbook'/d) for d in ['guide.html','examples','data','PROMPTS.md']]
pairs += [(f,root/d/f.name) for d in dirs[a.tool] for f in sorted((src/'skills').iterdir())]
def same(x,y):
 if x.is_file(): return y.is_file() and filecmp.cmp(x,y,shallow=False)
 return y.is_dir() and sorted(i.name for i in x.iterdir())==sorted(i.name for i in y.iterdir()) and all(same(i,y/i.name) for i in x.iterdir())
todo=[]
for x,y in pairs:
 if not x.exists() or x.is_symlink() or any(i.is_symlink() for i in x.rglob('*')): p.error(str(x))
 if any(i.is_symlink() or (i.exists() and not i.is_dir()) for i in y.parents if i.is_relative_to(root)) or y.is_symlink() or any(i.is_symlink() for i in y.rglob('*')): p.error(str(y))
 if y.exists():
  if not same(x,y): p.error('Conflict, nothing copied: '+str(y))
 else: todo.append((x,y))
for x,y in todo:
 print('PLAN' if a.check else 'ADD',y)
 if not a.check:
  y.parent.mkdir(parents=True,exist_ok=True)
  if x.is_dir(): shutil.copytree(x,y)
  else:
   with y.open('xb') as dest: dest.write(x.read_bytes())
  if not same(x,y): raise RuntimeError(y)
print('Pending' if a.check else 'Added',len(todo))
