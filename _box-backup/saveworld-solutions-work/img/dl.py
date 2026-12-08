import json,urllib.request,urllib.parse,sys,re
UA={'User-Agent':'SavingPlanetsBot/1.0 (founder@savingplanets.com)'}
L=[l.split('|',1) for l in open('list.txt').read().strip().splitlines()]
meta={}
for name,title in L:
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',format='json',titles=title,prop='imageinfo',iiprop='url|extmetadata',iiurlwidth=2000))
    p=list(json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA)))['query']['pages'].values())[0]
    ii=p['imageinfo'][0]; m=ii['extmetadata']
    src=ii.get('thumburl') or ii['url']
    open(name+'.orig','wb').write(urllib.request.urlopen(urllib.request.Request(src,headers=UA)).read())
    meta[name]=dict(title=title,page=ii['descriptionurl'],lic=m.get('LicenseShortName',{}).get('value'),licurl=m.get('LicenseUrl',{}).get('value'),artist=re.sub('<[^>]+>','',m.get('Artist',{}).get('value','')).strip(),credit=re.sub('<[^>]+>','',m.get('Credit',{}).get('value','')).strip()[:200])
    print(name,meta[name])
json.dump(meta,open('meta.json','w'),indent=1)
