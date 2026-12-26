import sys,glob,subprocess,shutil
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
G=Path('C:/Projeto/RedShelterGodot'); O=Path(sys.argv[1])/'presskit'; R=G/'trailer-steam/render'
q=lambda n:sorted((str(p) for p in (R/n).iterdir() if p.suffix in('.jpg','.png')))
ST=dict(run='pk_corrida 79',runner_select='pk_corredores 79',shelter='pk_abrigo 40',horde_defense='pk_defesa 185',gate_night='x_portao 169',burning_village='x_fogo 456',hospital='x_hospital 279',demolition_van='x_furgao 350',colossus='x_colosso 451',boss_giant='x_giant 140',boss_arsonist='x_incendiario 358',boss_nurse='x_enfermeira 180',boss_alligator='x_jacare 140',boss_spider='x_aranha 180',boss_plant='x_planta 140',boss_king='x_rei 220')
for n,v in ST.items():
    a,i=v.split(); Image.open(q(a)[int(i)]).convert('RGB').save(O/f'{n}.jpg',quality=88,optimize=True,progressive=True)
Image.open(G/'trailer-steam/gemini/arte_final.jpg').convert('RGB').resize((1920,1080),Image.LANCZOS).save(O/'cast_1920x1080.jpg',quality=88,optimize=True,progressive=True)
(O/'runners').mkdir(exist_ok=True)
for r in 'duda iris sergio karina hugo olga joao rita vitor'.split():
    im=Image.open(G/('art/loading/loading_corrida.jpg' if r=='duda' else f'art/loading/runner_{r}.jpg')).convert('RGB')
    im.save(O/f'runners/{r}.jpg',quality=88,optimize=True,progressive=True)
# GIFs: 480 px, 12 quadros/s
GF=dict(boss_giant=('x_giant',90,60),boss_arsonist=('x_incendiario',290,60),colossus=('x_colosso',400,60),burning_village=('x_fogo',560,60),run=('pk_corrida',40,30))
def gif(kv):
    n,(a,i,f)=kv; fs=q(a)[i:i+int(2.8*f)]
    l=Path(sys.argv[2])/f'{n}.txt'; l.write_text(''.join(f"file '{p.replace(chr(92),'/')}'\nduration {1/f}\n" for p in fs))
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',str(l),'-vf','fps=12,scale=480:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer:bayer_scale=4',str(O/f'{n}.gif')],check=True)
with ThreadPoolExecutor(3) as e: list(e.map(gif,GF.items()))
