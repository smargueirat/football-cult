"""Reglas para ocultar Pro:Direct tras 7 días de bloqueo. Uso: python3 scripts/catalog-mining/check_prodirect_hide.py"""
import sys,os,time,tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shopify_feed_to_csv as s
s.CACHE_DIR=tempfile.mkdtemp(); b=os.path.join(s.CACHE_DIR,'b.json'); c=os.path.join(s.CACHE_DIR,'shopify_www.prodirectsport.es_football-kits.json')
def age(p,d): open(p,'w').close(); t=time.time()-d*86400; os.utime(p,(t,t))
H=lambda bd,cd:(age(b,bd),age(c,cd),s.prodirect_boots_hidden(b))[2]
assert not H(6.9,6.9)            # todavía no
assert H(7.05,7.09)              # domingo 27, sigue bloqueado
assert not H(7.05,0.1)           # domingo normal y lento
assert H(9,0.1)                  # desbloqueado un martes: botas ocultas hasta releerlas
assert not H(0.1,0.1)            # recuperado
os.remove(b); assert not s.prodirect_boots_hidden(b)  # archivo perdido != bloqueo
print('reglas ok')
