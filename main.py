from __future__ import annotations
import argparse,json,re
from pathlib import Path
CITE=re.compile(r"\[(S\d+)\]")
def check(answer: str, sources: dict[str,str]) -> dict:
 refs=CITE.findall(answer); unknown=sorted(set(refs)-set(sources)); bad_urls=sorted(k for k,u in sources.items() if not re.match(r"^https?://[^\s]+$",u))
 sentences=[x.strip() for x in re.split(r"(?<=[.!?])\s+",answer.strip()) if x.strip()]
 uncited=[x for x in sentences if not CITE.search(x)]
 return {"citation_count":len(refs),"unknown_source_ids":unknown,"invalid_source_urls":bad_urls,"uncited_sentences":uncited,"valid_structure":not unknown and not bad_urls,"note":"This checks citation structure and URL syntax, not whether sources support the claims."}
def main():
 p=argparse.ArgumentParser(); s=p.add_subparsers(dest="cmd",required=True); c=s.add_parser("check"); c.add_argument("file"); a=p.parse_args(); d=json.loads(Path(a.file).read_text()); print(json.dumps(check(d["answer"],d["sources"]),indent=2))
if __name__=="__main__":main()
