from pathlib import Path as P
import gzip,struct,json,subprocess as sp
old=P('../r275/dist');dst=P('dist')
raw=gzip.decompress((old/'residencia02.ds').read_bytes()[4:])
base=4+struct.unpack_from('<I',raw)[0]
spec,blocks,images,light=json.loads(raw[4:base])
old=P("../r276/dist")
