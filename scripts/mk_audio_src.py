import re, sys, os
LABEL=re.compile(r'^[一二三四五六七八九十]+$')
def paras(path):
    s=open(path,encoding='utf-8').read()
    seg=s.split('## 二　原文')[1].split('## 三　脉络')[0]
    blocks=[]
    for chunk in re.split(r'^### ', seg, flags=re.M)[1:]:
        lines=chunk.split('\n')[1:]
        txt='\n'.join(l.strip() for l in lines if l.strip())
        if txt: blocks.append(txt)
    return blocks
for name in sys.argv[1:]:
    src='book/'+name+'.md'
    ps=paras(src)
    open('audio_src/'+name+'.md','w',encoding='utf-8').write('\n\n'.join(ps)+'\n')
    print(name, len(ps), '段', sum(len(p) for p in ps), '字')
