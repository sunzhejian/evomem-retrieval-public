import json,re
def tokens(text):return set(re.findall(r"[a-z0-9]+|[\u4e00-\u9fff]",text.casefold()))
def search(records,query,k=3):
    if isinstance(k,bool) or not isinstance(k,int) or not 1<=k<=100:raise ValueError("invalid k")
    q=tokens(query);matches=[];ids=set()
    for r in records:
        id_=str(r["id"])
        if id_ in ids:raise ValueError("duplicate id")
        ids.add(id_);v=tokens(r["text"]);overlap=q&v
        if overlap:matches.append({"id":id_,"score":round(len(overlap)/len(q|v),6),"matched":sorted(overlap),"source":r["source"]})
    return sorted(matches,key=lambda m:(-m["score"],m["id"]))[:k]
if __name__=="__main__":
    print(json.dumps(search([{"id":"a","text":"water level monitoring","source":"synthetic"},{"id":"b","text":"rain sampling","source":"synthetic"}],"water level"),indent=2))
