"""Build the smaller browser view. Evidence and original excerpts remain in the ledger."""
from verify import load,data
import json,gzip,sys
keys='先 先条 先出典 先番号 先名称 先題名 先法令名 照合版 方式 結果 附則 根拠 掲載照合 附則追跡 定義出典 指定箇所出典 公布日 元抽出附則 再構成 起点原文 改正出典 別作用域出典'.split()
rows={i:{k:r[k] for k in keys if k in r} for i,r in load('thirteen').items()}
assert len(rows)==75209
if '--write' in sys.argv:
 (data/'thirteenweb.bin').write_bytes(gzip.compress(json.dumps(rows,ensure_ascii=False,separators=(',',':')).encode(),mtime=0))
assert load('thirteenweb')==rows
