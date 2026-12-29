import json,re,sys,math,collections,os,warnings
warnings.filterwarnings('ignore')
import pymupdf
HERE=os.path.dirname(os.path.abspath(__file__))
W=os.path.join(HERE,"../../../auditor/data/work/")
G=HERE+"/"   # lecture PDFs from Google Drive go here
L={
'52':"1-12A 13-21P 22E 23P 24-25VI 26N 27-28P 29LF 30P 31-32AE 33-35LF 36-39P 40B 41-45F 46-47M 48-49P 50BA 51-54X 55-64PA 65-68V 69-75BA 76P 77-78BA 79PA 80G 81AH 82-83G 84AH 85G 86-87AH 91N 92S 93N 94VI 95-96N 97-100AS",
'51':"1-4A 6A 7-8F 9-10A 13P 15P 18P 20P 22LF 24P 26P 30-31P 33B 34-35F 37F 38LF 40LF 45M 47-50AS 51S 53-54PA 56-57PA 60-63V 65BA 70BA 71-74S 75X 77X 78AE 80G 83G 85G 86AH 89AH 93FT 94-95N 97-98N 99FT",
'50':"1-2A 4-6A 7-9E 10-11A 12F 13H 14A 15-18H 19-23P 24F 25-26P 27LF 29P 30B 31-33P 35-36P 37E 38F 41B 43LF 45B 47-50M 51-52PA 54-55PA 57PA 60PA 61-64V 65BA 66FT 67-69BA 73BA 74S 77PA 78-80X 82AE 84BA 86-87G 88-91AH 92VI 95VI 96N 98-99N 100-101FT",
'49':"1-8A 9-12H 13-21P 23-24P 25E 26F 27E 28F 29B 30F 31-32LF 33B 34M 35-38PA 39-40BA 41S 42FT 43-45S 46AE 47-48G 49-50AH 51VI 53N 54-55FT 56S 57E 58P 59M 60S 61F 62VI 63LF 64E 65P",
'48':"1-9A 10E 11-12H 13A 14-24P 25A 26-27F 28E 29M 30-34LF 35B 36-40M 41-45X 46-51PA 52-56BA 57-59V 60S 61PA 62-63G 64AE 65AH 66-67FT 68-70VI 71-72N 73AH 74PA 75P",
'47':"1-12A 13H 14B 15H 16B 17H 18B 19P 20-23E 24-31P 32VI 33-34P 35H 36P 37F 38B 39F 40N 41F 42VI 43-44F 45-46M 47-48F 49M 50B 51V 52B 53-55LF 56-59FT 60-61N 62-63VI 64-65N 66PA 67V 68BA 69PA 70V 71-72BA 73-74PA 75V 76BA 77PA 78V 79PA 80V 81BA 82PA 83BA 84AH 85-87G 88AH 89F 90-91AE 92AH 93AE 94AH 95G 96-99X"}
def ex(s):
    d={}
    for t in s.split():
        a,b,c=re.match(r'(\d+)(?:-(\d+))?([A-Z]+)',t).groups()
        for i in range(int(a),int(b or a)+1): d[str(i)]=c
    return d
txt=lambda q:' '.join([q.get('stem') or '',' '.join(str(v) for v in (q.get('choices') or {}).values()),q.get('key_concept') or '',q.get('explanation') or ''])
def tok(s): return [w for w in re.findall(r'[a-z][a-z0-9\-]{2,}',s.lower()) if w not in ST]
ST=set("the and for with that this which following most likely patient year old man woman has had was are from his her what presents would not who caused cause after common common-ly disease can were years history".split())
Q=[]; miss=[]
for c in ['52','51','50','49','48','47','46','45','44','41-43']:
    for q in json.load(open(W+f'gi_{c}_MCQ.json',encoding='utf-8'))['questions']:
        lab=ex(L[c]).get(q['number']) if c in L else None
        Q.append((c,q,lab))
        if c in L and not lab: miss.append(c+':'+q['number'])
print('unlabelled',len(miss))
docs=[collections.Counter(tok(txt(q))) for _,q,_ in Q]
df=collections.Counter(w for d in docs for w in d); n=len(docs)
def vec(d,df=df,n=n):
    v={w:(1+math.log(k))*math.log((n+1)/(df.get(w,0)+1)) for w,k in d.items()}; z=math.sqrt(sum(x*x for x in v.values())) or 1
    return {w:x/z for w,x in v.items()}
V=[vec(d) for d in docs]; cos=lambda a,b:sum(x*b.get(w,0) for w,x in a.items())
lab=[i for i,x in enumerate(Q) if x[2]]
def knn(i):
    s=sorted(((cos(V[i],V[j]),j) for j in lab if j!=i),reverse=True)[:5]; c=collections.Counter()
    for x,j in s: c[Q[j][2]]+=x
    return c.most_common(1)[0][0],s[0]
ok=sum(knn(i)[0]==Q[i][2] for i in lab); print('kNN leave-one-out',ok,len(lab),round(ok/len(lab),3))
T=collections.defaultdict(collections.Counter)
for i,(c,q,l) in enumerate(Q):
    if c in L:
        if l: T[l][c]+=1
    elif len(docs[i])>3: T[knn(i)[0]]['old']+=1
ys=['52','51','50','49','48','47','old']; tot={y:sum(T[l][y] for l in T) for y in ys}
print('tot',tot)
rows=[]
for l in T:
    s=sum(T[l][y] for y in ys[:-1]); rows.append((s/sum(tot[y] for y in ys[:-1])*100,l))
for p,l in sorted(rows,reverse=True): print(f'{l:3} {p:5.1f}%',[T[l][y] for y in ys], f"old {T[l]['old']/tot['old']*100:.1f}%")
# hot pages
F={'A':['L1A_Over','L1B_Abd'],'H':['L2_'],'E':['L3_'],'P':['L4,5'],'F':['L6_'],'B':['L8A','L8B'],'LF':['L9_'],'M':['L11_'],'AS':['L12_'],'AE':['L13_'],'FT':['L14_'],'V':['L15_Viral'],'BA':['L16_'],'PA':['L17_','L18A','L18B'],'X':['L19_'],'AH':['L20_'],'VI':['L21_'],'N':['L22_'],'G':['L23_'],'S':['L24A','L24B']}
files=os.listdir(G); hot=collections.defaultdict(list)
for l,ps in F.items():
    pg=[]
    for p in ps:
        f=next(x for x in files if x.startswith(p) and x.endswith('.pdf')); d=pymupdf.open(G+f)
        for k,pp in enumerate(d): pg.append((p,k+1,collections.Counter(tok(pp.get_text()))))
    dd=collections.Counter(w for x in pg for w in x[2]); pv=[(a,b,vec(x,dd,len(pg))) for a,b,x in pg]
    C=collections.Counter(); ex_=collections.defaultdict(list)
    for c,q,ll in Q:
        if ll!=l: continue
        a=q.get('correct'); ans=str((q.get('choices') or {}).get(a,''))if isinstance(a,str) else ''
        v=vec(collections.Counter(tok((q['stem'] or '')+' '+(ans+' ')*3+(q.get('key_concept') or ''))),dd,len(pg))
        r=sorted(((cos(v,w),a_,b_) for a_,b_,w in pv),reverse=True)[:2]
        for s,a_,b_ in r:
            if s>.12: C[(a_,b_)]+=1; ex_[(a_,b_)].append(c+'#'+q['number'])
    print(l,[f"{a}p{b}x{k}" for (a,b),k in sorted(C.most_common(14))])
N=[('L4, 5, 7, 10 Physiology','P'),('L1 Anatomy','A'),('L17, 18 พยาธิ/โปรโตซัว','PA'),('L16 Bacteria','BA'),('L6 Patho foregut','F'),('L24 Stool exam/culture','S'),('L23 GI drug','G'),('L11 Midgut/hindgut','M'),('L15 Virus','V'),('L9 LFT','LF'),('L22 Nutrition','N'),('L20 Anthelmintics','AH'),('L19 X-ray','X'),('L3 Embryo','E'),('L21 Vitamins','VI'),('L14 Food toxicology','FT'),('L8 Patho ตับ/ตับอ่อน','B'),('L13 Antiemetics','AE'),('L12 Ascitic fluid','AS'),('L2 Histology (ไม่สอบ MCQ)','H')]
def rng(a):
    a=sorted(a); o=[]
    for x in a:
        if o and x==o[-1][1]+1: o[-1][1]=x
        else: o.append([x,x])
    return ', '.join(str(p) if p==r else f'{p}–{r}' for p,r in o) or '–'
Y=['52','51','50','49','48','47']
with open(sys.argv[1],'a',encoding='utf-8',newline='\n') as f:
    f.write('| Lecture | '+' | '.join('MCQ '+y for y in Y)+' |\n|'+'---|'*7+'\n')
    for nm,l in N: f.write(f'| {nm} | '+' | '.join(rng([int(q['number']) for c,q,x in Q if c==y and x==l]) for y in Y)+' |\n')
    f.write('''
## ข้อจำกัดของการวิเคราะห์นี้

- การจัดข้อสอบ 47–52 เข้า lecture ทำโดยอ่านโจทย์แบบย่อกับคำตอบ ข้อที่คาบเกี่ยว 2 lecture นับแค่ lecture เดียว
- ข้อที่ไม่มีในดัชนี (69 ข้อ) คือข้อที่จำโจทย์ไม่ได้ ไม่มีคำตอบ หรือจัดกลุ่มไม่ได้
- เลขหน้าได้จากการจับคู่คำในโจทย์กับคำในสไลด์ ใช้เป็นจุดเริ่ม ไม่ใช่ขอบเขตทั้งหมดของข้อสอบ
- เฉลยบางข้อใน MedLib เป็น AI ร่าง หรือขัดกับเฉลยเดิม ให้ดูหมายเหตุในข้อนั้น
''')
