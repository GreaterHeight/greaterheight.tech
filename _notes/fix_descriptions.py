import re,html,sys,json
NEW={
'/case-studies/salon-booking/':"Salon booking software prototype: real-time appointments, walk-in queues and POS for African beauty and wellness businesses. Seeking a founding client.",
'/culture/':"Careers at GreaterHeight Technologies: career paths, open roles, CSR and what it means to join a world-class software engineering team based in Lagos, Nigeria.",
'/industries/education-elearning/':"eLearning software development in Nigeria: learning management, student information and exam platforms for schools, universities and EdTech companies.",
'/industries/media-entertainment/':"Media and entertainment technology for Africa: streaming, content management, audience engagement and monetisation platforms for publishers and creators.",
'/industries/real-estate/':"Real estate software development in Nigeria: property listing platforms, CRM and PropTech products for developers, estate agencies and investment platforms.",
'/insights/brochure/':"Download the GreaterHeight Technologies 2026 company brochure: a clear overview of our services, team, delivery processes and more than 15 years of experience.",
'/insights/faq/':"IT outsourcing FAQ: answers to common questions about working with GreaterHeight, including the engagement process, pricing, delivery, team and standards.",
'/insights/white-papers/':"African technology white papers: free research from GreaterHeight on AI, software engineering, cloud, data and technology strategy for African enterprises.",
'/legal/cookies/':"Cookie policy for GreaterHeight Technologies: which cookies our website uses, why we use them and how you can manage or withdraw your cookie preferences.",
'/legal/disclaimer/':"Website disclaimer for GreaterHeight Technologies: important information about the limits of the content and information provided on this website. Please read.",
'/services/':"IT engagement models: six ways to work with GreaterHeight, from Dedicated Team and Fixed-Scope Project to Staff Augmentation, Managed Services and more.",
'/services/development-centres/':"Offshore development centre in Lagos: a permanent, managed engineering team with dedicated infrastructure and stable costs, without recruitment overhead.",
'/what-we-do/ai/':"AI and machine learning services in Nigeria: production-ready ML systems, AI agents, predictive analytics and conversational AI for African enterprises.",
'/what-we-do/data/':"Data engineering and analytics services: data warehouses, analytics pipelines, cloud data platforms and BI solutions for African enterprises and growing firms.",
'/what-we-do/data/cloud-devops/':"Cloud and DevOps services: cloud-native architecture, infrastructure as code with Terraform, CI/CD pipelines and Kubernetes from GreaterHeight Technologies.",
'/what-we-do/digital-pr-communication/blog-network/':"Blog placement in Nigeria: get published on 10 to 100 curated Nigerian, African and global blog platforms, with writing included on every order. From ₦75,000.",
'/what-we-do/digital-pr-communication/quarterly-retainer/':"PR retainer in Nigeria: a 12-week media coverage commitment with a monthly coverage plan, a dedicated account manager and pan-African reach in top outlets.",
'/what-we-do/engineering/cross-platform/':"Cross platform app development: build once and deploy everywhere with React Native and Flutter, using one shared codebase across iOS, Android and web.",
'/what-we-do/engineering/mobile-app/':"Mobile app development in Nigeria: native and cross-platform iOS and Android apps built for production, from consumer products to enterprise tools at scale.",
'/what-we-do/engineering/qa/':"Software testing services for web and mobile apps: manual and automated testing, regression suites, performance testing and security QA from GreaterHeight.",
'/what-we-do/engineering/support/':"Software product support services: SLA-backed maintenance for live software, with bug triage, feature updates, infrastructure monitoring and operations.",
'/what-we-do/enterprise/':"Enterprise technology solutions in Nigeria: digital transformation, IoT, blockchain, legacy modernisation and IT strategy for large organisations in Africa.",
'/what-we-do/enterprise/blockchain/':"Blockchain development in Nigeria: enterprise blockchain platforms, smart contracts, tokenisation and distributed ledger apps for regulated industries.",
'/what-we-do/enterprise/it-strategy/':"IT strategy consulting for Nigerian and African enterprises: structured technology planning using a five-stage method, from assessment through to governance.",
'/what-we-do/marketing/content/':"Content marketing services in Nigeria: strategy and content that builds authority, attracts the right audience and generates demand for technology products.",
'/what-we-do/marketing/display/':"Display advertising campaigns: programmatic display, retargeting and brand awareness campaigns across premium African and global digital media, run by our team.",
'/what-we-do/marketing/lead-gen/':"B2B lead generation services: multi-channel campaigns for technology, professional services and enterprise sales pipelines, planned and run by GreaterHeight.",
'/what-we-do/marketing/online-reputation/':"Online reputation management in Nigeria: monitor, manage and improve your brand's presence across reviews, social media and search results for your brand.",
'/who-we-are/our-approach/':"Our approach to software projects: how GreaterHeight works from first conversation to final handover, built on candour, context and knowledge transfer.",
'/who-we-are/our-infrastructure/':"Software development tools and infrastructure: the engineering stack, cloud, delivery, security systems and proprietary products GreaterHeight runs on.",
'/who-we-are/our-values/':"GreaterHeight company values: our six core values, eSMIRT (Excellence, Service, Mentoring, Innovation, Respect and Transformational Leadership) in practice.",
'/who-we-are/processes/methodology/':"Software development methodology: agile and hybrid approaches tailored to each engagement, iterative, transparent and built around your project outcomes.",
'/who-we-serve/individuals/':"Personal brand websites for professionals, founders and creators: digital authority platforms, portfolio sites, LinkedIn engineering and content systems.",
'/who-we-serve/organisations/':"Software for NGOs and institutions: technology for religious bodies, professional associations and schools, including membership, fundraising and learning.",
}
bad=[(u,len(d)) for u,d in NEW.items() if not 150<=len(d)<=160]
print('out of range:',bad)
if bad or '--apply' not in sys.argv: sys.exit()
for u,d in NEW.items():
    p='.'+u+'index.html'; s=open(p,encoding='utf-8').read()
    m=re.search(r'<meta name="description" content="(.*?)"',s); old=m.group(1)
    assert d.count('"')==0 and '<' not in d
    n=s.count(old); s=s.replace(old,d)
    # og/twitter descriptions with escaped variants
    for pat in ('property="og:description"','name="twitter:description"'):
        s=re.sub(r'(<meta %s content=")[^"]*(")'%re.escape(pat),lambda m:m.group(1)+d+m.group(2),s)
    open(p,'w',encoding='utf-8').write(s); print(u,'replaced',n)
