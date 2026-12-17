"""Entry: JSON Cleanup Sprint (pivot: binary-search insertion dedupe).

Writes the Node.js 22 program to /output/entry.txt.
Mechanism: NO Map, NO sort-then-scan. Each record is inserted into an
already-sorted array via binary search on BigInt(id); a duplicate id is
dropped on the spot (first occurrence wins, because only the first insert
lands). Dedupe + sort happen together, during insertion.
"""
import os

JS = "const fs=require('fs');let a=JSON.parse(fs.readFileSync(0,'utf8')),o=[];for(const r of a){let x=BigInt(r.id),l=0,h=o.length;while(l<h){let m=l+h>>1,y=BigInt(o[m].id);if(y<x)l=m+1;else if(y>x)h=m;else{l=-1;break}}if(l>=0)o.splice(l,0,r)}process.stdout.write(JSON.stringify(o));"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JS)

if __name__ == "__main__":
    main()
