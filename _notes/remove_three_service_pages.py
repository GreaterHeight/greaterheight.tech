import re,os,shutil
def sub(p,a,b,n=1,regex=False):
    s=open(p,encoding='utf-8').read()
    if regex:
        s2,c=re.subn(a,b,s,flags=re.S)
    else:
        c=s.count(a); s2=s.replace(a,b)
    assert c==n,(p,a[:60],c,n)
    open(p,'w',encoding='utf-8').write(s2)
# services hub: remove three cards, fix count
for slug in ('delivery-pods','development-centres','team-extension'):
    sub('services/index.html',r'\n        <a href="/services/%s/" style="text-decoration:none;" class="card">.*?</a>'%slug,'',1,True)
sub('services/index.html','<h2>Seven Service Lines</h2>','<h2>Four Service Lines</h2>')
# why-nigeria
p='why-nigeria/index.html'
sub(p,'<a href="/services/development-centres/" class="btn-secondary">Our Development Centres</a>','<a href="/services/" class="btn-secondary">Our Engagement Models</a>',2)
sub(p," GreaterHeight's development centres are fully equipped with redundant power and connectivity.","")
sub(p,"GreaterHeight's development centre model is specifically designed to manage these trade-offs — with the infrastructure, HR, and cultural investment already in place.","GreaterHeight can help you plan for these trade-offs when you build an engineering team in Nigeria.")
sub(p,"Our development centres give international clients access to Nigeria's talent pool","We help international clients access Nigeria's talent pool")
sub(p,"GreaterHeight can establish your development centre, place engineers with your team, or deliver your project end-to-end from Lagos.","GreaterHeight can place engineers with your team, or deliver your project end-to-end from Lagos.")
# videos
p='insights/videos/index.html'
sub(p,"<h3>Scaling Engineering Teams Without Hiring: Three Models</h3>","<h3>Scaling Engineering Teams Without Hiring</h3>")
sub(p,"Staff augmentation, delivery pods, and dedicated development centres — when each model is the right choice and how to transition between them.","Staff augmentation and other ways to add engineering capacity without permanent hires: when each is the right choice.")
# enterprise
sub('what-we-do/enterprise/index.html',"and delivery pods that provide the engineering capacity to execute.","and dedicated engineering teams that provide the capacity to execute.")
# fintech article
sub('insights/blog/fintech-nigeria-software-teams/index.html',"from individual engineers to full delivery pods.","from individual engineers to full project teams.")
# home contact form
sub('index.html',"\n              <option>Delivery Pod</option>","")
# llms.txt (hand written line)
sub('llms.txt',"How clients work with GreaterHeight: AI engineering, delivery pods, development centres, IT consulting and team extension.","How clients work with GreaterHeight: AI engineering, IT consulting, staff augmentation and enterprise advisory.")
# generator: remove the three page definitions and retarget links
p='generate_pages.py'; s=open(p,encoding='utf-8').read()
for slug in ('delivery-pods','development-centres','team-extension'):
    s,c=re.subn(r'PAGES\.append\(\{\n    "path": "/services/%s",.*?\n\}\)\n\n'%slug,'',s,flags=re.S); assert c==1,(slug,c)
s,c=re.subn(r'href="/services/(team-extension|delivery-pods|development-centres)/"','href="/services/"',s); print('generator hrefs',c)
open(p,'w',encoding='utf-8').write(s)
# delete pages and their share cards
for slug in ('delivery-pods','development-centres','team-extension'):
    shutil.rmtree('services/'+slug)
    f='assets/images/og/pages/services-%s.jpg'%slug
    if os.path.exists(f): os.remove(f)
# keyword map
import csv
rows=list(csv.reader(open('_notes/keyword-map.csv',encoding='utf-8')))
rows=[r for r in rows if r[0] not in ('/services/team-extension/','/services/delivery-pods/','/services/development-centres/')]
csv.writer(open('_notes/keyword-map.csv','w',newline='',encoding='utf-8')).writerows(rows); print('map rows',len(rows)-1)
