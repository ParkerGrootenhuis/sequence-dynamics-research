import matplotlib.pyplot as p
from matplotlib.patches import FancyBboxPatch
from verify_bases import sub
fig=p.figure(figsize=(11.5,6.3),facecolor='#faf9f5')
a=fig.add_axes([0,0,1,1]);a.set_xlim(0,115);a.set_ylim(0,63);a.axis('off')
ink='#132e43';gray='#496072';teal='#007766';red='#b84b26'
def label(x,y,s,size=12,c=ink,b=False,**kw):
    a.text(x,y,s,fontsize=size,color=c,weight='bold' if b else 'normal',va='center',**kw)
label(4,58.5,'Why base 9 loops early and base 10 escapes the first return',20,ink,True)
label(4,54.2,'Each dot marks a position after the leading 1. Filled dots are the odd entries of Pascal’s triangle.',12,gray)
for r in range(9):
    y=48-r*4.8
    c=red if r==7 else teal if r==8 else ink
    label(4,y,f'Row {r}',11,c,r>=7)
    for k in range(r+1):
        a.scatter(35+(k-r/2)*5,y,s=150,facecolor=c if sub(k,r) else '#faf9f5',edgecolor=c if sub(k,r) else '#b9c7cc',lw=1.4)
label(4,4,'Before the first wrap, a filled position k contributes the digit −k modulo the base.',11,gray)
for y,c,b,r,old,new,n in [(48,teal,9,8,'101','101',144),(26,red,10,7,'109876543','103',162)]:
    a.add_patch(FancyBboxPatch((62,y-17.6),49,19.3,boxstyle='round,pad=0.3,rounding_size=1',fc='white',ec='#d6e0df'))
    label(64,y-1,f'BASE {b}    /    ROW {r}',11,c,True)
    label(64,y-5,f'Earlier state',11,gray)
    label(86,y-5,old,14,ink,True,family='monospace')
    label(64,y-9,f'After {n} steps',11,gray)
    label(86,y-9,new,14,ink,True,family='monospace')
    label(64,y-14,'Same state. Period 72.' if b==9 else 'New state. Later fate open.',13,c,True)
fig.savefig('Pascal_Return.png',dpi=150)
