"""Retrieve accession-identified public mitochondrial records with provenance."""
import hashlib, json, time, re
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlencode
from datetime import datetime, timezone

PANEL = [
    ("NC_012920.1", "modern human", "rCRS"),
    ("AM948965.1", "Neanderthal", "Vindija 33.16"),
    ("FM865407.1", "Neanderthal", "Feldhofer 1"),
    ("FM865408.1", "Neanderthal", "Feldhofer 2"),
    ("FM865409.1", "Neanderthal", "El Sidron 1253"),
    ("FM865410.1", "Neanderthal", "Vindija 33.25"),
    ("FM865411.1", "Neanderthal", "Mezmaiskaya 1"),
    ("FR695060.1", "Denisovan", "Denisovan reference"),
]
# Published comparison panel: https://doi.org/10.1093/gbe/evx114
def retrieve(acc):
    urls = [
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?" + urlencode(dict(db="nuccore", id=acc, rettype="fasta", retmode="text")),
        "https://www.ebi.ac.uk/ena/browser/api/fasta/" + acc,
    ]
    failures = []
    for attempt in range(2):
        for url in urls:
            try:
                with urlopen(Request(url, headers={"User-Agent":"ProjectAtlas-Research/0.1"}), timeout=30) as r:
                    data = r.read()
                lines = data.decode("ascii").strip().splitlines()
                if not lines or not lines[0].startswith(">") or sum(x.startswith(">") for x in lines)!=1:
                    raise ValueError("not a single FASTA record")
                if not re.search(r"(?<![A-Za-z0-9_.])"+re.escape(acc)+r"(?![A-Za-z0-9_.])",lines[0]):
                    raise ValueError("response accession/version mismatch: "+lines[0])
                seq = "".join(lines[1:]).upper()
                if not 15000 <= len(seq) <= 18000 or set(seq)-set("ACGTRYSWKMBDHVN"):
                    raise ValueError("unexpected mitochondrial sequence")
                return lines[0], seq, hashlib.sha256(data).hexdigest(), url
            except Exception as e:
                failures.append(str(e))
        time.sleep(2)
    raise RuntimeError(acc+" retrieval failed: "+"; ".join(failures))

def main():
    rows=[]; raw=[]; folder=Path("retrieved"); folder.mkdir(exist_ok=True)
    for acc,taxon,specimen in PANEL:
        header,seq,sha,url=retrieve(acc)
        fasta=">"+acc+"\n"+"\n".join(seq[i:i+80] for i in range(0,len(seq),80))+"\n"
        (folder/(acc+".fa")).write_text(fasta,encoding="ascii")
        raw.append(fasta)
        rows.append(dict(accession=acc,taxon=taxon,specimen=specimen,source_header=header,length=len(seq),source_response_sha256=sha,normalized_fasta_sha256=hashlib.sha256(fasta.encode("ascii")).hexdigest(),url=url,retrieved_utc=datetime.now(timezone.utc).isoformat()))
        time.sleep(.4)
    Path("raw.fa").write_bytes("".join(raw).encode("ascii"))
    Path("manifest.json").write_text(json.dumps(rows,indent=2)+"\n")
    print("Retrieved",len(rows),"accession-verified records")
if __name__=="__main__": main()
