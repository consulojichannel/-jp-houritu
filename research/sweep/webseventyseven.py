"""Build the smaller browser view. Evidence and original excerpts remain in the ledger."""
from verify import load,data
import json,gzip,sys
keys='先API 先取得 先XML_SHA256 API 取得 元XML_SHA256 先 先条 先出典 先番号 先名称 先題名 先法令名 照合版 方式 結果 附則 根拠 掲載照合 附則追跡 定義出典 指定箇所出典 公布日 元抽出附則 再構成 起点原文'.split()
rows={i:{k:r[k] for k in keys if k in r} for i,r in load('seventyseven').items()}
assert len(rows)==135354
if '--write' in sys.argv:
 (data/'seventysevenweb.bin').write_bytes(gzip.compress(json.dumps(rows,ensure_ascii=False,separators=(',',':')).encode(),mtime=0))
assert load('seventysevenweb')==rows

