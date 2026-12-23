import json, os, re, colorsys, collections
p='/workspace/personal-site-assets/psychology-histomap.json'
d=json.load(open(p))
M=d['milestones']; br={b['key']:b for b in d['branches']}
req=['id','year','yearLabel','branch','titleEn','titleZh','thinker','work','summaryEn','summaryZh','significance']
errs=[]
ids=[e['id'] for e in M]
dups=[k for k,v in collections.Counter(ids).items() if v>1]
if dups: errs.append(('dup',dups))
if [ (e['year'],e['id']) for e in M]!=sorted((e['year'],e['id']) for e in M): errs.append('unsorted')
for e in M:
    for f in req:
        if f not in e or e[f] in ('',None): errs.append(('empty',e['id'],f))
    if not isinstance(e['year'],int): errs.append(('year type',e['id']))
    if e['branch'] not in br: errs.append(('branch',e['id']))
    if e['significance'] not in (1,2,3): errs.append(('sig',e['id']))
    if not re.fullmatch(r'[a-z0-9-]+',e['id']): errs.append(('slug',e['id']))
    if e['year']<0 and 'BCE' not in e['yearLabel']: errs.append(('bce label',e['id']))
    if not re.search(r'[\u4e00-\u9fff]', e['titleZh']+e['summaryZh']): errs.append(('zh',e['id']))
def hue(h):
    h=h.lstrip('#'); r,g,b=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return colorsys.rgb_to_hls(r,g,b)[0]*360
for b in d['branches']:
    for c in (b['color'],b['colorLight']):
        hu=hue(c)
        if 255<=hu<=320: errs.append(('purple',b['key'],c,hu))
print('bytes',os.path.getsize(p),'count',len(M),'range',M[0]['yearLabel'],'->',M[-1]['yearLabel'], M[0]['year'], M[-1]['year'])
print('per branch',dict(collections.Counter(e['branch'] for e in M)))
print('significance',dict(collections.Counter(e['significance'] for e in M)))
print('branch hues',{b['key']:round(hue(b['color'])) for b in d['branches']})
print('errors',errs)
for e in M: print(e['year'], e['branch'][:6], e['id'], '|', e['yearLabel'], '|', e['significance'])
