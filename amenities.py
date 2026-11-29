"""Water refill stations and vending machines on campus.

Both lists come from CSU's own pages (checked November 25, 2026), keyed by the campus map's
building codes. Where CSU's list names a building differently from the map, the map's code is
used: the Business Building is Monte Ahuja Hall (BU), the Urban Building is Glickman-Miller
Hall (UR), the Center for Innovation in Medical Professions is the College of Health (CH) and
the Law Building is Wolstein Hall (LB). The Middough Building isn't on the campus map, so its
station is listed without a map link.
"""

WATER_SOURCE = "https://www.csuohio.edu/sustainability/water-refill-stations"
VENDING_SOURCE = "https://csuohio.edu/campus-vending"
VENDING_REFUNDS = "hospitality@csuohio.edu"
VENDING_PAYMENT = "Coins, bills, credit cards and Apple Pay or Google Pay, depending on the machine"

# code: [where in the building]
WATER = {
    "AC": ["1st floor by the restroom", "2nd floor by the restroom", "3rd floor by the restroom"],
    "BH": ["1st floor, north end, east side", "1st floor, north end, west side"],
    "BU": ["1st floor by the restroom"],
    "CH": ["1st floor by room 112", "2nd floor by room 244"],
    "JH": ["1st floor, east end", "1st floor, west end", "2nd floor, west end", "3rd floor, west end"],
    "LB": ["Basement by room 62", "1st floor by the women's restroom", "2nd floor by room 227"],
    "LL": ["Basement by the restroom", "Atrium by the restroom", "1st floor by the restroom", "2nd floor by the restroom"],
    "PH": ["1st floor by the restrooms", "2nd floor by the restrooms", "3rd floor by the restrooms"],
    "PE": ["Basement by the men's restroom", "2nd floor by the restrooms"],
    "PS": ["2nd floor by the women's restroom"],
    "RC": ["1st floor by the restrooms", "2nd floor by the restrooms", "3rd floor by the restrooms"],
    "RT": ["1st floor, east and west sides", "2nd floor, east side", "3rd floor, east side",
           "4th floor, east side", "5th floor, east side", "12th floor by the men's restroom"],
    "SI": ["1st floor, physics hallway, east side", "2nd floor by the restrooms", "3rd floor by the restrooms",
           "4th floor by the restrooms"],
    "SC": ["1st floor by the restrooms", "2nd floor by the restrooms", "3rd floor by the restrooms"],
    "UN": ["4th floor"],
    "UR": ["1st floor by the restrooms"],
}
WATER_OFF_MAP = [("Middough Building", ["5th floor by the dance studio"])]

# code: (what's sold, [where in the building])
VENDING = {
    "BH": ("Snacks and drinks", ["3rd floor"]),
    "TA": ("Snacks and drinks", ["2nd and 5th floors"]),
    "CH": ("Snacks and drinks", ["Drinks on the 1st floor", "Snacks and drinks on the 2nd floor"]),
    "JH": ("Snacks and drinks", ["1st floor"]),
    "WH": ("Snacks and drinks", ["1st floor"]),
    "EC": ("Snacks and drinks", ["1st floor game room"]),
    "FT": ("Snacks and drinks", ["1st floor lobby"]),
    "FH": ("Drinks", ["1st floor lounge"]),
    "FM": ("Snacks and drinks", ["Idea Center, 6th floor"]),
    "PE": ("Snacks and drinks", ["Drinks on the 1st floor by the gymnasium", "Snacks and drinks in the sub-basement"]),
    "LB": ("Snacks and drinks", ["1st floor lounge"]),
    "LL": ("Drinks", ["Rawson Learning Commons, level -2"]),
    "MU": ("Snacks and drinks", ["Near room 18"]),
    "PH": ("Snacks and drinks", ["1st floor by the delivery door"]),
    "PS": ("Snacks and drinks", ["2nd floor lounge"]),
    "RT": ("Snacks and drinks", ["1st floor lobby"]),
    "RC": ("Snacks and drinks", ["1st and 3rd floors, on the Innerlink"]),
    "TD": ("Drinks", ["Pavilion, 1st floor"]),
    "SI": ("Snacks and drinks", ["1st floor lounge", "2nd floor, on the Innerlink to Berkman Hall"]),
    "SC": ("Snacks and drinks", ["1st floor stairwell"]),
    "UR": ("Snacks and drinks", ["Basement lounge"]),
    "WO": ("Snacks and drinks", ["Snacks on the 4th and 2nd floors (athletics office)"]),
}


def water_count():
    return sum(len(v) for v in WATER.values()) + sum(len(s) for _n, s in WATER_OFF_MAP)
