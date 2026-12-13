# Converting python data strucutures into JSON string and vice versa
d = {
    "PONumber" : 2608,
    "Shipping Instructions" : {'name': 'John Silver',
                               "Address" : {
                                   'street' : '426 Light Street',
                                   'city' : 'South San Francisco',
                                   'state' : 'CA',
                                   "zipcode" : 99237,
                                   "country" : 'United States of America'},
                                'Phone' :[
                                    {'type': 'Office', 'number' : '809-123-9309'},
                                    {'type' : "Mobile", "number" : "417-123-4567"}
                                ]
                               }
}

# import data into json
import json

with open("po.json", "w") as outfile:
    json.dump(d, outfile)

# loading contents from a json file
with open("po.json",) as fp:
    data = json.load(fp)
    print(data)