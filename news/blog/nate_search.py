"""네이트 뉴스 검색. 사용: python3 nate_search.py 20261231 한전 변압기 해상풍력 (첫 값은 이 날짜부터). 기사 주소는 https://m.news.nate.com/view/번호"""
import sys,time,re,html,subprocess,urllib.parse
from concurrent.futures import ThreadPoolExecutor as T
def f(q):
    out=[]
    for pg in (1,2):
        u='https://m.news.nate.com/search?q='+urllib.parse.quote(q.encode('cp949'))+f'&page={pg}'
        for k in range(4):
            b=subprocess.run(['curl','-sL','-m','20','-A','Mozilla/5.0',u],capture_output=True).stdout
            if len(b)>20000: break
            time.sleep(2+2*k)
        t=b.decode('cp949','ignore')
        for h,x in re.findall(r'<a[^>]+href="([^"]*view/20\d+n\d+[^"]*)"[^>]*>(.*?)</a>',t,re.S):
            x=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',x))).strip()
            i=re.search(r'20\d{6}n\d+',h).group()
            if x and i>=sys.argv[1]: out.append((i,x[:120]))
    return q,out
seen=set()
with T(3) as p:
    for q,o in p.map(f,sys.argv[2:]):
        print('##',q,len(o))
        for i,x in o:
            if i in seen: continue
            seen.add(i); print(i,x)
