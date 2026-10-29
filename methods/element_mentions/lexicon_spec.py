"""Text correspondence to the cached Mapillary checkpoint's complete label set.

Aliases are explicit lexical correspondences, not a learned urban taxonomy.
Ambiguous expressions are preserved instead of assigned to a convenient leaf.
"""

ALIASES = {
0: 'bird|pigeon|sparrow|seagull|crow|raven|duck|chicken|goose',
1: 'dog|cat|cow|cattle|goat|horse|sheep|pig|donkey|deer|ground animal',
2: 'curb|kerb|curbstone|kerbstone',
3: 'fence|fencing|picket fence|chain link fence|wire fence|boundary fence',
4: 'guardrail|guard rail|crash barrier|safety barrier|roadside barrier',
5: 'barrier|bollard|roadblock|road block|traffic barrier|jersey barrier',
6: 'wall|retaining wall|boundary wall|brick wall|stone wall',
7: 'bike lane|cycle lane|bicycle lane|cycling lane|cycle path|bike path',
8: 'unmarked crossing|unmarked crosswalk|plain crosswalk',
9: 'curb cut|kerb cut|curb ramp|kerb ramp|dropped curb|dropped kerb',
10: 'parking lot|car park|parking space|parking area|parking bay',
11: 'pedestrian area|pedestrian plaza|pedestrian zone|plaza|pedestrian square',
12: 'rail track|railway track|railroad track|train track|tram track|rail line',
13: 'road|street|roadway|avenue|highway|boulevard|alley|lane|carriageway|intersection|junction',
14: 'service lane|service road|access road|frontage road',
15: 'sidewalk|footpath|footway|pedestrian walkway|pedestrian path',
16: 'bridge|overpass|viaduct|footbridge|flyover',
17: 'building|house|apartment block|apartment building|shop|store|warehouse|shed|hut|shack|cottage|skyscraper|church|mosque|temple|office block|residential block|facade',
18: 'tunnel|underpass',
19: 'person|people|pedestrian|man|woman|boy|girl|child|crowd|individual',
20: 'bicyclist|cyclist|bicycle rider',
21: 'motorcyclist|motorcycle rider|motorbike rider',
22: 'other rider|horseback rider|horse rider',
23: 'zebra crossing|striped crossing|crosswalk marking|crossing marking|pedestrian crossing marking|painted crosswalk',
24: 'lane marking|road marking|lane arrow|road arrow|centerline|centreline|center line|centre line|lane divider|white line|yellow line|stop line',
25: 'mountain|hill|hillside|mountainside|mountain range',
26: 'sand|sandy shoulder|sandy ground|sandy verge',
27: 'sky|cloud|cloud cover',
28: 'snow|snowbank|snow cover|snow covered ground',
29: 'terrain|soil|earth|dirt|bare ground|unpaved ground|ground|gravel shoulder|dirt shoulder|dirt verge',
30: 'vegetation|tree|grass|shrub|bush|greenery|hedge|foliage|flower|lawn|palm|woodland|forest',
31: 'water|river|lake|pond|canal|stream|sea|ocean|puddle|waterway',
32: 'banner|bunting',
33: 'bench|park bench|street bench',
34: 'bike rack|bicycle rack|cycle rack|bicycle stand',
35: 'billboard|advertising board|advertisement board|advertising sign',
36: 'catch basin|storm drain|drain grate|drainage grate|gully grate|stormwater drain',
37: 'cctv camera|surveillance camera|security camera|cctv',
38: 'fire hydrant|hydrant',
39: 'junction box|electrical box|utility box|electrical cabinet|utility cabinet|transformer box',
40: 'mailbox|postbox|post box|letterbox',
41: 'manhole|manhole cover|access cover',
42: 'phone booth|telephone booth|phone box|telephone box',
43: 'pothole',
44: 'streetlight|street light|street lamp|lamppost|lamp post|street lighting|streetlighting',
45: 'street pole|signpost|sign post|non utility pole',
46: 'traffic sign frame|road sign frame|sign frame|sign gantry',
47: 'utility pole|power pole|electric pole|electricity pole|telephone pole|telegraph pole|powerline pole|power line pole',
48: 'traffic light|traffic signal|signal light|stoplight|stop light',
49: 'back of traffic sign|back of road sign|rear of road sign|sign back|back facing sign',
50: 'front of traffic sign|front of road sign|stop sign|speed limit sign|yield sign|give way sign|directional road sign|warning sign|traffic sign face',
51: 'trash can|garbage can|rubbish bin|litter bin|waste bin|dustbin|trash bin',
52: 'bicycle|pedal cycle',
53: 'boat|ship|canoe|sailboat|motorboat|yacht|kayak',
54: 'bus|coach|minibus|school bus|city bus',
55: 'car|sedan|suv|automobile|taxi|hatchback|limousine',
56: 'caravan|camper|motorhome|campervan|recreational vehicle|rv',
57: 'motorcycle|motorbike|moped|motor scooter',
58: 'train|tram|streetcar|locomotive|rail vehicle|light rail vehicle',
59: 'other vehicle|rickshaw|tuk tuk|tuktuk|three wheeler|auto rickshaw|tractor|golf cart|excavator|bulldozer|forklift',
60: 'trailer|tow trailer|utility trailer',
61: 'truck|lorry|pickup|pickup truck|delivery truck|dump truck|tanker truck',
62: 'stroller|pram|pushchair|wheelchair|wheelbarrow|handcart|hand cart|shopping cart|pushcart',
}

# Synsets only expand lexical coverage within the same declared physical class.
# Expansions are limited to noun first senses, with a recorded path to the root.
WORDNET_ROOTS = {
0: ['bird.n.01'],
1: ['dog.n.01','cat.n.01','cattle.n.01','horse.n.01','sheep.n.01','goat.n.01'],
3: ['fence.n.01'], 13: ['road.n.01'], 17: ['building.n.01'],
25: ['mountain.n.01','hill.n.01'], 30: ['plant.n.02','foliage.n.01'],
31: ['body_of_water.n.01'], 33: ['bench.n.01'], 52: ['bicycle.n.01'],
53: ['boat.n.01'], 54: ['bus.n.01'], 55: ['car.n.01'],
57: ['motorcycle.n.01'], 58: ['train.n.01'], 61: ['truck.n.01'],
}

# An underspecified reference is retained at all compatible leaves as unresolved.
# These sets do not become additional outcome classes or added thematic groups.
AMBIGUOUS = {
'crosswalk': [8,23], 'pedestrian crossing': [8,23],
'traffic sign': [49,50], 'road sign': [49,50], 'roadside sign': [49,50],
'directional sign': [49,50], 'sign': [32,35,49,50], 'signage': [32,35,49,50],
'pole': [45,47], 'post': [45,47],
'pavement': [13,15], 'path': [7,11,15,29], 'pathway': [7,11,15,29],
'walkway': [11,15], 'plant': [17,30], 'garden': [11,30],
'bike': [52,57], 'bike rider': [20,21,22], 'rider': [20,21,22],
'vehicle': list(range(52,63)), 'traffic': list(range(52,63)),
'van': [55,59,61], 'minivan': [55,59], 'light': [44,48],
'railing': [3,4,5], 'rail': [4,12],
}

NOT_OBJECT_COMPOUND_HEADS = {
 'image','picture','photo','photograph','mural','portrait','advertisement',
 'paint','painting','pattern','design','style','sign','signage','symbol','logo',
}
DEPICTION_NOUNS = {'mural','portrait','advertisement','billboard','poster','painting'}

EXCLUSION_EXPLANATIONS = {
63: 'Car Mount: capture apparatus, excluded from environmental comparisons',
64: 'Ego Vehicle: capture vehicle, excluded from environmental comparisons',
}
