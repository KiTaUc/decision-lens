def score(options,criteria):
    weights={c['name']:c['weight'] for c in criteria}; ranked=[]
    for option in options:
        total=sum(option['ratings'].get(name,0)*weight for name,weight in weights.items()); ranked.append({'name':option['name'],'score':round(total,2),'missing':[n for n in weights if n not in option['ratings']]})
    return sorted(ranked,key=lambda row:-row['score'])
def constraints(options,forbidden):
    return [o['name'] for o in options if any(tag in forbidden for tag in o.get('tags',[]))]
