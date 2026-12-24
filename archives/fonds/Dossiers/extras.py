for n in (7228,7229,14456,14457):d.pop(n,None)
d[3614]['note']+=' Les parents proposés par jetienne sont écartés. Les dates feraient de Sébastien Simonin un père à environ douze ans.'
d[15]['sources'].extend(['H8','H10'])
src['H8']['url']=''
mar.update({15:('4 OCT 1879','Riedseltz (Bas-Rhin)','H1'),30:('10 JAN 1827','Riedseltz (Bas-Rhin)','H6'),61:('16 SEP 1805','Riedseltz (Bas-Rhin)','H7'),31:('23 JUL 1856','Altenstadt (Bas-Rhin)','H3'),62:('22 FEB 1816','Altenstadt (Bas-Rhin)','H3'),124:('30 JAN 1769','Altenstadt (Bas-Rhin)','H3')})
for n,p in d.items():
 if n in [116032,116033,116038,116039]:p['note']+=' Cette attribution du XVIᵉ siècle, proposée par Jean-Louis Strauss, reste fragile.'
 p['note']=p['note'].strip()
 if n==7:p['note']=p['note'].replace('décédé durant son enfance','décédé lorsque Nicolas était jeune')
 p['branch']=('grand-mère maternelle' if n>>max(0,n.bit_length()-3)==7 else 'grand-père maternel' if n==6 else 'grand-père paternel' if n>>max(0,n.bit_length()-3)==4 else 'grand-mère paternelle' if n==5 else '')
 for k in ('bp','dp'):
  if ', Bas-Rhin, France' in p[k]:p[k]=p[k].replace(', Bas-Rhin, France',' (Bas-Rhin)')
