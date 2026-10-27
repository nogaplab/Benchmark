"""Copy TREK's knowledge base and task file, renaming cities that TREK named after their airport's town."""
import sys, csv, os, re, shutil
sys.stdout.reconfigure(encoding='utf-8'); csv.field_size_limit(10**9)
TREK, REN, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
SRC=TREK+'/api/data/v2/'
ren={r['old']:r['new'] for r in csv.DictReader(open(REN,encoding='utf-8'),delimiter='\t')}
AREA={'Bedfordshire':'Luton','Jebel Ali':'Jebel Ali','Narita':'Narita'}  # label added to a name that would clash after merging
order=sorted(ren,key=len,reverse=True)
def sub(old,new,t):
    tail=new[len(old):] if new.startswith(old) else ''   # "Kansas" -> "Kansas City": leave an existing "Kansas City" alone
    guard=r'(?!'+re.escape(tail)+r')' if tail else ''
    return re.sub(r'(?<![\w-])'+re.escape(old)+r'(?![\w-])'+guard,new,t)
def sub_all(t):
    for o in order: t=sub(o,ren[o],t)
    return t
def read(p):
    with open(p,encoding='utf-8',newline='') as f:
        r=csv.DictReader(f); return r.fieldnames, list(r)
def write(p,fields,rows):
    with open(p,'w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
log=[]
os.makedirs(OUT,exist_ok=True)
for d in ('flight_data',):
    os.makedirs(OUT+'/'+d,exist_ok=True)
    for fn in os.listdir(SRC+d):
        if not fn.endswith('.csv'): shutil.copy(SRC+d+'/'+fn,OUT+'/'+d+'/'+fn); continue
        fields,rows=read(SRC+d+'/'+fn); n=0
        for r in rows:
            for c in [x for x in ('departure_city','arrival_city','city') if x in r]:
                if r[c] in ren: r[c]=ren[r[c]]; n+=1
        write(OUT+'/'+d+'/'+fn,fields,rows); log.append(f'{d}/{fn}: {n} city fields renamed')
for d,suffix,idcol,namecol in [('hotel_data','_hotel.csv','hotel_id','name'),('attraction_data','_attraction.csv','attraction_id','attraction_name'),('car_data','_rental_cars.csv','car_id',None)]:
    os.makedirs(OUT+'/'+d,exist_ok=True)
    files={fn[:-len(suffix)]:fn for fn in os.listdir(SRC+d) if fn.endswith(suffix)}
    merged={}
    for city,fn in files.items():
        if city in ren: continue
        merged[city]=read(SRC+d+'/'+fn)
    for city,fn in sorted(files.items()):
        if city not in ren: continue
        new=ren[city]; fields,rows=read(SRC+d+'/'+fn)
        for r in rows:
            for c in fields:
                if c!='pickup_location' and isinstance(r[c],str): r[c]=sub(city,new,r[c])
        if new in merged:
            tf,trows=merged[new]; names={x[namecol] for x in trows} if namecol else set()
            nxt=max(int(float(x[idcol])) for x in trows)+1
            for r in rows:
                if namecol and r[namecol] in names:
                    old=r[namecol]; r[namecol]=f'{old} ({AREA[city]})'; log.append(f'name clash in {new}: "{old}" from {city} -> "{r[namecol]}"')
                r[idcol]=str(nxt); nxt+=1
            trows.extend(rows); log.append(f'{d}: {city} merged into existing {new} ({len(rows)} rows, ids renumbered)')
        else:
            merged[new]=(fields,rows); log.append(f'{d}: {city} -> {new} ({len(rows)} rows)')
    for city,(fields,rows) in merged.items():
        write(OUT+'/'+d+'/'+city+suffix,fields,rows)
q=open(TREK+'/trek_queries.csv',encoding='utf-8').read()
open(OUT+'/trek_queries.csv','w',encoding='utf-8',newline='').write(sub_all(q))
shutil.copy(REN,OUT+'/city_renames.tsv')
open(OUT+'/city_renames_log.txt','w',encoding='utf-8').write('\n'.join(log)+'\n')
print('\n'.join(l for l in log if 'clash' in l or 'merged' in l or 'flight' in l))
