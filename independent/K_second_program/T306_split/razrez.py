# Iz nespremenjene kode K (vogali.hpp) naredi visit z izstopom na globini D.
import re,sys
s=open(sys.argv[1]+'/vogali.hpp').read()
i=s.index('    bool visit(State& s) {'); j=s.index('    bool solve(Cells domains')
b=s[i:j]
b=b.replace('bool visit(State& s) {\n        cnt.nodes++;','bool razrez(State& s,int g) {\n        if (g==0) {meja.push_back(s);return false;}\n        cnt.nodes++;')
assert b.count('visit(include)')==1
b=b.replace('visit(include)','razrez(include,g-1)')
s=s[:j]+'    vector<State> meja;\n'+b+s[j:]
open('vogali_r.hpp','w').write(s)
