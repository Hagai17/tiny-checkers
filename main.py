import lzma as z,base64 as b,os
d=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(d,"p1.txt")).read()+open(os.path.join(d,"p2.txt")).read()
exec(z.decompress(b.b85decode(s.strip())))
