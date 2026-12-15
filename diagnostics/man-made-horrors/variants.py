from convert import convert,Path
from render import render
import subprocess,sys
def export(key,src):
 convert(Path('E:/Downloads')/(src+'.glb'),key)
 render(key)
 subprocess.run(['magick',str(Path(__file__).parent/(key+'.png')),'-alpha','off','-define','dds:compression=none','gfx/models/rt_machinery/'+key+'.dds'],check=True)
if __name__=='__main__':
 for shade in ['pink','orange','honey']:export('zac_'+shade,'zac ('+shade+')')
