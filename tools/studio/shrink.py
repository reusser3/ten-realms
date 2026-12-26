"""Shrinks the design files for the studio page, because one page may hold 256 MB at most.
Use: python3 shrink.py <folder with json files>. The studio page opens both kinds."""
import sys,glob,gzip,base64,json,os
for f in glob.glob(sys.argv[1]+'/*.json'):
    s=open(f,'rb').read()
    if s[:5]==b'{"z":' or len(s)<1e6:continue
    open(f,'w').write(json.dumps({'z':base64.b64encode(gzip.compress(s,6,mtime=0)).decode()}))
