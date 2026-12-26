#include "vogali.hpp"
int main(){init_field();check_hill();Bits guide=mask({0,1,3,4,9,10,14,17,23,27,28,30,31,38,47,48,49,53,65,77});int d;read(cin,d);Fixed f;Four k;for(auto&a:f)a=read_set(cin);for(int&x:k)read(cin,x);Counters c;Distance di;Solver S(f,d,di,c);S.preferred=guide;bool z=S.solve(initial(f),k);printf("cel %s vozlisc %llu\n",z?"obstaja":"ne",(unsigned long long)c.nodes);}
