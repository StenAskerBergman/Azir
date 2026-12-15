from pathlib import Path
import convert,render,subprocess
here=Path(__file__).parent
stage=here/'candidates'
stage.mkdir(exist_ok=True)
convert.out=render.out=stage
convert.here=render.here=stage
models={'chassis':'blitzcrank','steel_blitzcrank':'blitzcrank (steel)','riot_blitzcrank':'riot_blitzcrank','timeless_victorious_blitzcrank':'timeless_victorious_blitzcrank','red_blitzcrank':'blitzcrank (red)','blue_blitzcrank':'blitzcrank (blue)','command_victorious':'victorious_blitzcrank (1)'}
if __name__=='__main__':
 for key,source in models.items():
  convert.convert(Path('E:/Downloads')/(source+'.glb'),key)
  render.render(key)
  subprocess.run(['magick',str(stage/(key+'.png')),'-alpha','off','-define','dds:compression=none',str(stage/(key+'.dds'))],check=True)
  subprocess.run(['magick',str(stage/(key+'_rest.png')),'-trim','+repage','-resize','128x59','-gravity','center','-background','none','-extent','130x60','-define','dds:compression=none','-define','dds:mipmaps=0',str(stage/(key+'_icon.dds'))],check=True)
 subprocess.run(['magick','montage',*[str(stage/(k+'_rest.png')) for k in models if k!='chassis'],'-tile','3x2','-geometry','180x155','-background','#373c40',str(here/'candidates.png')],check=True)

