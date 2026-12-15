from convert import convert,Path
from render import render
import sys,traceback
keys=['iblitzcrank','victorious_blitzcrank','lancer_paragon','lancer_rogue','witchs_brew','special_weapon_zac']
if __name__=='__main__':
 for k in sys.argv[1:] or keys:
  try:
   src={'lancer_paragon':k+'_blitzcrank','lancer_rogue':k+'_blitzcrank','witchs_brew':"witch's_brew_blitzcrank"}.get(k,k)
   convert(Path('E:/Downloads')/(src+'.glb'),k)
   render(k)
  except Exception:traceback.print_exc()
