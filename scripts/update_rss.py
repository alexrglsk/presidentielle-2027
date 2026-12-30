import json,urllib.request,xml.etree.ElementTree as ET,datetime,email.utils,re,html,pathlib
feeds=[('Franceinfo','public','https://www.franceinfo.fr/politique.rss'),('BFMTV','private','https://www.bfmtv.com/rss/politique/'),('France 24','public','https://www.france24.com/fr/france/rss')]
articles=[];errors=[]
for name,category,url in feeds:
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 Presidentielle2027 RSS reader'})
  with urllib.request.urlopen(req,timeout=25) as res: raw=res.read(4000000)
  root=ET.fromstring(raw)
  for item in root.findall('.//item')[:30]:
   def txt(tag):return (item.findtext(tag) or '').strip()
   title=html.unescape(re.sub('<[^>]*>','',txt('title')))
   link=txt('link'); date=txt('pubDate')
   if not title or not link.startswith('https://'):continue
   try:date=email.utils.parsedate_to_datetime(date).isoformat()
   except Exception:date=None
   articles.append({'source':name,'category':category,'title':title[:250],'link':link,'date':date})
 except Exception as exc:errors.append(name+': '+str(exc)[:90])
articles.sort(key=lambda x:x['date'] or '',reverse=True)
path=pathlib.Path('data/articles.json')
if not articles and path.exists():
 print('Aucune source accessible : conservation des données précédentes',errors)
else:
 path.write_text(json.dumps({'updated_at':datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),'articles':articles,'errors':errors},ensure_ascii=False,indent=2)+'\n')
 print('Articles:',len(articles),'Erreurs:',errors)
