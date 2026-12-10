# Imagens estáticas de referência, NÃO screenshots de janela.
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
out=Path(__file__).parent/'evidence'
for dark in (False,True):
    bg,panel,surface,fg,accent=('#10141C','#171D28','#1D2635','#E2E8F0','#79A8ED') if dark else ('#F8FAFC','#EEF1F5','#FFFFFF','#1E293B','#475569')
    for scale in (1,1.25,1.5,2):
        w,h=int(800*scale),int(650*scale);im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im)
        def txt(x,y,s,size=16,col=fg):d.text((int(x*scale),int(y*scale)),s,fill=col,font=ImageFont.truetype('DejaVuSans.ttf',int(size*scale)))
        def box(x,y,x2,y2,col):d.rounded_rectangle(tuple(int(v*scale) for v in (x,y,x2,y2)),radius=int(10*scale),fill=col)
        txt(28,20,'MY ANOTHER • MODELO ESTÁTICO • NÃO É CAPTURA NATIVA',13)
        txt(28,54,'Adaptive — laboratório sintético',26)
        box(28,108,772,260,panel);txt(48,126,'Aparência',20);box(48,166,350,210,surface);txt(62,177,'Tema: '+('Escuro' if dark else 'Claro'));box(380,166,752,210,surface);txt(394,177,'Destaque: '+accent)
        box(28,280,772,468,panel);txt(48,304,'Bloqueando — acesso oculto',22);txt(48,348,'Revogação solicitada. Aguardando confirmação.');box(48,395,270,440,accent);txt(62,407,'Acesso indisponível',15,bg if dark else '#ffffff')
        box(28,488,772,600,panel);txt(48,510,'Cerimônia encerrada',20);txt(48,550,'Nenhum dado privado visível.')
        txt(28,620,f'Escala de desenho: {int(scale*100)}% — não equivale a DPI do Windows.',12)
        im.save(out/f'mockup-{"dark" if dark else "light"}-{int(scale*100)}.png')
