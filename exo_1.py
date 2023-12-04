import json
# j = json.loads("./movies_mongodb.json") CETTE SYNTAXE AURAIT MARCHé POUR UN JSON VALIDE
with open("./movies_mongodb.json") as f:
    # lines = f.readlines()
    content = [json.loads(i) for i in f.readlines()]
    pretty_obj = json.dumps(content[1], indent=4)
print(len(content))

for value in content[0].values():

        print(value)
