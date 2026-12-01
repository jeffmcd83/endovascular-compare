import json;d=json.load(open('/workspace/endovascular-specs/verified/products.json'))
print('FILL',d['fill_rate_overall_pct'],'%',d['fill_rate'],'products',len(d['products']))
