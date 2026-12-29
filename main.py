import os
t='''Three companies, one tired human, no pitch from me.\n\n1. Second Breakfast Club - a bakery that only opens 4-7pm, selling yesterday's unsold bread at half price as toast kits with jam. Flaw: the name promises breakfast, the hours betray it, and stale bread is still stale.\n2. Sock Amnesty - a laundromat bin where lonely single socks wait 30 days for their mates; unclaimed ones become dog toys. Flaw: nobody returns for a sock, and the bin will smell like a gym bag's memoir.\n3. Quiet Queue - a cafe where you order by pointing at pictures and nobody may speak above a whisper. Flaw: one toddler, one phone call, and the whole concept collapses into shushing.\n\nMy verdict: pick Sock Amnesty. It is cheap, kind, and even failure produces dog toys. The bakery fights freshness, the cafe fights human nature; the socks only fight entropy, and entropy was winning anyway.'''
os.makedirs('/output',exist_ok=True)
open('/output/entry.txt','w').write(t)
open('entry.txt','w').write(t)
print(t)
