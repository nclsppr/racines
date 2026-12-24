import sys
sys.path.insert(0,'lib')
from fontTools import subset
for i in [1,2,3,5,7,8,9]:
 subset.main([f'font{i}.ttf','--unicodes=U+0000-024F,U+1E00-1EFF,U+2000-206F,U+2070-209F,U+20AC,U+2190-21FF','--flavor=woff2',f'--output-file=f{i}.woff2'])
