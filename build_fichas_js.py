# Junta todos los data/*.json en data/fichas.js para que la web funcione abriendo index.html desde el ordenador.
import json,glob,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
files=['data/tuyas.json']+[f'data/b{i}.json' for i in range(1,10)]
allf=[]
for f in files: allf+=json.load(open(f,encoding='utf-8'))
open('data/fichas.js','w',encoding='utf-8').write('window.FICHAS='+json.dumps(allf,ensure_ascii=False,separators=(',',':'))+';\n')
print(len(allf))
