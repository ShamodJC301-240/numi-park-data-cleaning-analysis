"""
generate_numi_park.py
Generates the full data universe for Numi Park — a town of 3,500 people.

Outputs (12 CSVs):
  residents.csv         — 3,500 people with names, addresses, jobs, households
  households.csv        — ~1,400 households
  buildings.csv         — every named structure in town
  businesses.csv        — shops, restaurants, services
  jobs.csv              — job listings / employers
  streets.csv           — all roads in Numi Park
  geography.csv         — lake, mountains, forests, parks, landmarks
  animals.csv           — wildlife and domestic animals in town
  vehicles.csv          — resident vehicles
  events.csv            — annual town events and activities
  emergency_services.csv— police, fire, medical incidents log
  utilities.csv         — water, power, waste per household

pip install faker
python generate_numi_park.py
"""

import csv
import random
from datetime import date, timedelta, datetime
from faker import Faker

fake = Faker()
Faker.seed(99)
random.seed(99)

TOWN        = "Numi Park"
STATE       = "VT"
ZIP_CODE    = "05742"
POP         = 3500
YEAR        = 2024


# ══════════════════════════════════════════════════════════════════════════════
# REFERENCE DATA
# ══════════════════════════════════════════════════════════════════════════════

STREET_NAMES = [
    "Maple Avenue", "Cedar Street", "Lakeview Drive", "Pine Ridge Road",
    "Birchwood Lane", "Summit Court", "Valley Road", "Elm Street",
    "Orchard Way", "River Bend Road", "Hilltop Circle", "Meadow Lane",
    "Forest Path", "Cobblestone Way", "Willow Creek Drive", "Sunrise Blvd",
    "Autumn Ridge Road", "Ironwood Street", "Clover Field Lane", "Misty Hollow",
    "Harbor View Road", "Stonegate Drive", "Fernwood Circle", "Blue Heron Way",
    "Numi Park Boulevard", "Town Center Drive", "Mill Pond Road", "Old Post Road",
]

NEIGHBORHOODS = [
    "Old Town", "Lakeside", "Pine Ridge", "Valley Commons",
    "Birchwood Estates", "The Summit", "Meadowbrook", "Millpond District",
]

BUILDING_TYPES = {
    "Government": [
        ("Numi Park Town Hall",         "1 Town Center Drive"),
        ("Numi Park Post Office",       "14 Maple Avenue"),
        ("Numi Park Public Library",    "22 Elm Street"),
        ("Numi Park DMV",               "88 Valley Road"),
        ("County Courthouse Annex",     "5 Cobblestone Way"),
        ("Numi Park Fire Station No.1", "30 Summit Court"),
        ("Numi Park Fire Station No.2", "112 Pine Ridge Road"),
        ("Numi Park Police Department", "10 Town Center Drive"),
        ("Public Works Department",     "200 Old Post Road"),
        ("Water Treatment Facility",    "400 Mill Pond Road"),
    ],
    "Bank": [
        ("Green Mountain Savings Bank",   "45 Maple Avenue"),
        ("First National Bank of Numi",   "2 Town Center Drive"),
        ("Lakeside Community Credit Union","18 Lakeview Drive"),
        ("Vermont Heritage Bank",         "77 Elm Street"),
    ],
    "Healthcare": [
        ("Numi Park Medical Center",      "150 Valley Road"),
        ("Summit Family Dental",          "34 Birchwood Lane"),
        ("Lakeside Pharmacy",             "66 Lakeview Drive"),
        ("Mountain View Urgent Care",     "90 Pine Ridge Road"),
        ("Green Valley Veterinary Clinic","12 Orchard Way"),
    ],
    "Education": [
        ("Numi Park Elementary School",   "80 Meadow Lane"),
        ("Numi Park Middle School",       "85 Meadow Lane"),
        ("Numi Park High School",         "91 Meadow Lane"),
        ("Little Sprouts Daycare",        "23 Clover Field Lane"),
        ("Numi Park Public Library",      "22 Elm Street"),
    ],
    "Worship": [
        ("St. Cedar Catholic Church",     "7 Cedar Street"),
        ("Numi Park Community Church",    "19 Maple Avenue"),
        ("Temple Beth Shalom",            "55 Orchard Way"),
        ("Grace Lutheran Church",         "43 Birchwood Lane"),
        ("Mountain Spirit Meditation",    "11 Misty Hollow"),
    ],
    "Recreation": [
        ("Numi Park Community Center",    "3 Town Center Drive"),
        ("Lakeview Public Pool",          "1 Lakeview Drive"),
        ("Pine Ridge Hiking Center",      "1 Forest Path"),
        ("Numi Park Baseball Diamond",    "Sunrise Blvd"),
        ("Summit Ski Lodge",              "1 Hilltop Circle"),
        ("Fernwood Disc Golf Course",     "Fernwood Circle"),
        ("Numi Park Farmers Market Shed", "Town Center Drive"),
    ],
    "Utility": [
        ("Numi Park Electric Substation", "300 Old Post Road"),
        ("Green Ridge Cell Tower A",      "Hilltop Circle"),
        ("Numi Park Recycling Center",    "250 Mill Pond Road"),
    ],
}

JOBS = [
    # Government / Public
    ("Mayor",                "Government",    85000,  120000),
    ("Town Clerk",           "Government",    42000,  58000),
    ("Police Officer",       "Government",    52000,  72000),
    ("Firefighter",          "Government",    48000,  68000),
    ("Librarian",            "Education",     38000,  55000),
    ("Public Works Worker",  "Government",    36000,  52000),
    # Healthcare
    ("Physician",            "Healthcare",   140000, 220000),
    ("Nurse",                "Healthcare",    58000,  85000),
    ("Pharmacist",           "Healthcare",    90000, 120000),
    ("Dentist",              "Healthcare",   130000, 200000),
    ("Veterinarian",         "Healthcare",   100000, 150000),
    ("EMT",                  "Healthcare",    40000,  58000),
    # Education
    ("Elementary Teacher",   "Education",     45000,  65000),
    ("High School Teacher",  "Education",     48000,  70000),
    ("School Principal",     "Education",     75000,  100000),
    ("Daycare Worker",       "Education",     28000,  40000),
    # Finance / Banking
    ("Bank Teller",          "Finance",       32000,  44000),
    ("Loan Officer",         "Finance",       55000,  85000),
    ("Accountant",           "Finance",       58000,  90000),
    ("Financial Advisor",    "Finance",       70000,  120000),
    # Retail / Food
    ("Grocery Store Clerk",  "Retail",        28000,  38000),
    ("Store Manager",        "Retail",        40000,  60000),
    ("Restaurant Cook",      "Food Service",  30000,  48000),
    ("Server",               "Food Service",  24000,  40000),
    ("Baker",                "Food Service",  32000,  50000),
    ("Barista",              "Food Service",  26000,  36000),
    # Trades
    ("Carpenter",            "Trades",        48000,  75000),
    ("Electrician",          "Trades",        55000,  85000),
    ("Plumber",              "Trades",        52000,  80000),
    ("HVAC Technician",      "Trades",        50000,  78000),
    ("Landscaper",           "Trades",        32000,  52000),
    ("Mechanic",             "Trades",        42000,  65000),
    # Tech / Remote
    ("Software Engineer",    "Technology",    85000, 145000),
    ("Remote Consultant",    "Technology",    65000, 120000),
    ("IT Support",           "Technology",    40000,  60000),
    # Other
    ("Artist",               "Creative",      25000,  60000),
    ("Farmer",               "Agriculture",   30000,  70000),
    ("Retired",              "Retired",        0,      0),
    ("Student",              "Education",      0,      0),
    ("Stay-at-home Parent",  "Household",      0,      0),
]

BUSINESSES = [
    # Grocery / Market
    ("Numi Park General Market",    "Grocery",         "55 Maple Avenue",          "Mon-Sun 7am-9pm"),
    ("Orchard Farm Stand",          "Farmer's Market", "Town Center Drive",        "Sat-Sun 8am-2pm"),
    ("Pine Ridge Natural Foods",    "Grocery",         "30 Pine Ridge Road",       "Mon-Sat 8am-8pm"),
    # Restaurants / Cafes
    ("The Lakeview Diner",          "Restaurant",      "10 Lakeview Drive",        "Mon-Sun 6am-10pm"),
    ("Cedar Street Bakery",         "Bakery",          "8 Cedar Street",           "Tue-Sun 6am-4pm"),
    ("Summit Grille",               "Restaurant",      "20 Hilltop Circle",        "Wed-Sun 11am-10pm"),
    ("Birchwood Brew Coffee",       "Cafe",            "40 Birchwood Lane",        "Mon-Sun 6am-6pm"),
    ("Numi Park Pizza Co.",         "Restaurant",      "62 Elm Street",            "Mon-Sun 11am-11pm"),
    ("The Hungry Bear Pub",         "Bar & Grill",     "15 Cobblestone Way",       "Mon-Sun 4pm-12am"),
    ("Maple Leaf Ice Cream",        "Dessert",         "33 Maple Avenue",          "Apr-Oct 11am-9pm"),
    # Retail
    ("Valley Hardware Store",       "Hardware",        "70 Valley Road",           "Mon-Sat 7am-7pm"),
    ("Numi Park Books & Gifts",     "Bookstore",       "24 Elm Street",            "Mon-Sat 9am-6pm"),
    ("Mountain Outfitters",         "Outdoor Gear",    "50 Pine Ridge Road",       "Mon-Sun 9am-7pm"),
    ("Lakeside Bait & Tackle",      "Sporting Goods",  "5 Lakeview Drive",         "Mon-Sun 5am-7pm"),
    ("Cedar Antiques & Finds",      "Antiques",        "9 Cedar Street",           "Thu-Sun 10am-5pm"),
    ("Numi Park Pharmacy",          "Pharmacy",        "66 Lakeview Drive",        "Mon-Sat 8am-8pm"),
    ("Valley Auto Parts",           "Auto",            "180 Valley Road",          "Mon-Sat 7am-6pm"),
    ("Green Thumb Garden Center",   "Garden",          "90 Orchard Way",           "Mar-Nov 8am-6pm"),
    # Services
    ("Summit Auto Repair",          "Auto Repair",     "200 Valley Road",          "Mon-Fri 8am-5pm"),
    ("Numi Park Hair Studio",       "Salon",           "28 Maple Avenue",          "Tue-Sat 9am-6pm"),
    ("Fernwood Yoga Studio",        "Fitness",         "3 Fernwood Circle",        "Mon-Sun 6am-8pm"),
    ("Blue Heron Realty",           "Real Estate",     "6 Blue Heron Way",         "Mon-Fri 9am-5pm"),
    ("Numi Park Vet Clinic",        "Veterinary",      "12 Orchard Way",           "Mon-Sat 8am-6pm"),
    ("Town Center Laundromat",      "Laundry",         "16 Town Center Drive",     "Mon-Sun 6am-10pm"),
    ("Stonegate Law Office",        "Legal",           "1 Stonegate Drive",        "Mon-Fri 9am-5pm"),
    ("Numi Park Inn & Suites",      "Hotel",           "100 Lakeview Drive",       "Mon-Sun 24hrs"),
    ("Hilltop Ski Rentals",         "Recreation",      "2 Hilltop Circle",         "Dec-Mar 8am-5pm"),
]

GEOGRAPHY = [
    # Water
    ("Mirror Lake",         "Lake",         "Northern edge of town",   "124-acre glacial lake, max depth 38ft, stocked with trout and bass"),
    ("Numi Creek",          "Creek",        "Runs through town center","Fed by Mirror Lake, flows south 4.2 miles through town"),
    ("Mill Pond",           "Pond",         "Near Mill Pond Road",     "Historic mill pond, 6 acres, popular for ice skating in winter"),
    ("Hidden Spring",       "Spring",       "Deep Forest Area",        "Natural freshwater spring, source of Numi Creek headwaters"),
    # Mountains / Elevation
    ("Summit Peak",         "Mountain",     "Northeast",               "Highest point at 3,847ft, groomed ski trails, hiking in summer"),
    ("Pine Ridge",          "Ridge",        "East of town",            "Long wooded ridge, 2,200ft elevation, popular hiking corridor"),
    ("Ironwood Bluff",      "Bluff",        "West of town",            "Dramatic rock face overlooking valley, 1,600ft, scenic overlook"),
    ("Meadow Hill",         "Hill",         "South of town",           "Gentle hill, 900ft, farmland and apple orchards on lower slopes"),
    # Forests
    ("Fernwood Forest",     "Forest",       "Northwest",               "2,800-acre mixed hardwood forest, maple, birch, oak, hiking trails"),
    ("Pine Ridge State Forest","Forest",    "East",                    "1,400-acre pine forest managed by state, logging permitted zones"),
    ("Birchwood Grove",     "Forest",       "South",                   "Small 200-acre birch grove, popular for fall foliage walks"),
    ("Misty Hollow Woods",  "Forest",       "West",                    "Dense hemlock forest in a valley hollow, year-round shade"),
    # Parks
    ("Numi Park Town Green","Park",         "Town Center",             "2-acre green with gazebo, benches, seasonal farmers market"),
    ("Lakeview Park",       "Park",         "Lakeside",                "8-acre lakefront park with beach, boat launch, picnic pavilions"),
    ("Meadowbrook Park",    "Park",         "Meadowbrook neighborhood","4-acre neighborhood park, baseball diamond, playground"),
    ("River Walk Trail",    "Trail",        "Along Numi Creek",        "2.1-mile paved trail following the creek through town"),
    ("Summit Trail System", "Trail",        "Pine Ridge / Summit Peak","18 miles of marked hiking and mountain bike trails"),
    # Other
    ("Old Quarry",          "Landmark",     "North end of Pine Ridge", "Abandoned granite quarry, now a swimming hole in summer"),
    ("Covered Bridge",      "Landmark",     "Mill Pond Road",          "Historic 1887 covered bridge over Numi Creek, on town registry"),
    ("Viewpoint Overlook",  "Overlook",     "Ironwood Bluff summit",   "Panoramic view of Mirror Lake and valley, accessible by trail"),
]

WILDLIFE = [
    ("White-tailed Deer",   "Mammal",    "Fernwood Forest / Meadows",  "Very common, often seen at forest edges at dusk"),
    ("Black Bear",          "Mammal",    "Fernwood Forest",            "Seasonal, occasionally enters neighborhoods seeking food"),
    ("Moose",               "Mammal",    "Near Mirror Lake / marshes", "Rare, spotted near lake in early morning"),
    ("Eastern Coyote",      "Mammal",    "Throughout",                 "Common, nocturnal, heard howling near Misty Hollow"),
    ("Red Fox",             "Mammal",    "Meadows and forest edge",    "Common, often seen in Meadowbrook neighborhood"),
    ("River Otter",         "Mammal",    "Numi Creek / Mirror Lake",   "Small population in creek, good indicator of water quality"),
    ("Beaver",              "Mammal",    "Mill Pond / Numi Creek",     "Active colony near Mill Pond, maintains several dams"),
    ("Raccoon",             "Mammal",    "Throughout town",            "Very common, known to raid garbage cans"),
    ("Eastern Gray Squirrel","Mammal",   "Throughout town",            "Abundant in all neighborhoods"),
    ("Snowshoe Hare",       "Mammal",    "Pine Ridge Forest",          "Common in winter, turns white in snow season"),
    ("Porcupine",           "Mammal",    "Fernwood Forest",            "Nocturnal, often found near hemlocks"),
    ("Little Brown Bat",    "Mammal",    "Throughout",                 "Active at dusk near Mirror Lake eating insects"),
    ("Striped Skunk",       "Mammal",    "Meadowbrook / forest edges", "Nocturnal, common but not often seen"),
    # Birds
    ("Common Loon",         "Bird",      "Mirror Lake",                "Summer resident on Mirror Lake, iconic call"),
    ("Bald Eagle",          "Bird",      "Mirror Lake / Numi Creek",   "2-3 breeding pairs near lake, visible year-round"),
    ("Great Blue Heron",    "Bird",      "Mirror Lake / Mill Pond",    "Common wading bird, stands motionless along shores"),
    ("Barred Owl",          "Bird",      "Fernwood Forest",            "Common, heard at night calling who-cooks-for-you"),
    ("Wild Turkey",         "Bird",      "Meadows and forest edge",    "Flocks of 10-20 common in fall near orchards"),
    ("Ruby-throated Hummingbird","Bird", "Gardens throughout town",    "Summer visitor, arrives May, departs September"),
    ("Peregrine Falcon",    "Bird",      "Ironwood Bluff",             "Nesting pair on cliff face since 2019"),
    ("Canada Goose",        "Bird",      "Mirror Lake / Town Green",   "Year-round residents, large flock on Town Green"),
    ("Osprey",              "Bird",      "Mirror Lake",                "Pair nests on platform near boat launch"),
    ("Pileated Woodpecker", "Bird",      "Fernwood Forest",            "Dramatic red-crested woodpecker, loud drumming"),
    # Fish
    ("Rainbow Trout",       "Fish",      "Mirror Lake / Numi Creek",   "Stocked annually, popular sport fishing"),
    ("Largemouth Bass",     "Fish",      "Mirror Lake",                "Native population, fishing season May-October"),
    ("Brook Trout",         "Fish",      "Upper Numi Creek",           "Native cold-water species in upper creek reaches"),
    ("Yellow Perch",        "Fish",      "Mirror Lake",                "Abundant, popular ice fishing target in winter"),
    ("Chain Pickerel",      "Fish",      "Mill Pond",                  "Ambush predator in weedy shallows of Mill Pond"),
    # Reptiles / Amphibians
    ("Painted Turtle",      "Reptile",   "Mill Pond / Mirror Lake",    "Very common, basks on logs on sunny days"),
    ("Eastern Garter Snake","Reptile",   "Meadows and gardens",        "Common, harmless, beneficial pest control"),
    ("Spring Peeper",       "Amphibian", "Wetlands near Mill Pond",    "Tiny frog, deafening chorus in April and May"),
    ("Spotted Salamander",  "Amphibian", "Fernwood Forest floor",      "Emerges in spring rains to breed in vernal pools"),
    # Insects / Other
    ("Monarch Butterfly",   "Insect",    "Meadows / milkweed patches", "Migratory, passes through Aug-Sept, declining"),
    ("Firefly",             "Insect",    "Meadows near forest edges",  "Common June-July, beloved summer evening display"),
    ("Luna Moth",           "Insect",    "Fernwood Forest",            "Large pale green moth, emerges May-June nights"),
]

EVENTS = [
    ("Numi Park Winter Carnival",     "January",   "Town Green & Mirror Lake",  "Ice sculpture contest, skating, sledding, hot cocoa"),
    ("Valentine's Maple Tap Festival","February",  "Fernwood Forest",           "Community maple syrup tapping, pancake breakfast"),
    ("Spring Fishing Derby",          "April",     "Mirror Lake",               "Annual trout derby, kids division, prizes"),
    ("Town Green Farmers Market",     "May-Oct",   "Town Green",                "Every Saturday 8am-2pm, local produce and crafts"),
    ("Numi Park Memorial Day Parade", "May",       "Numi Park Boulevard",       "Town parade, marching band, veterans honored"),
    ("Mirror Lake Regatta",           "June",      "Mirror Lake",               "Canoe and kayak races, open to all residents"),
    ("Numi Park 4th of July",         "July",      "Lakeview Park",             "Fireworks over Mirror Lake, live music, BBQ"),
    ("Summer Art & Music Festival",   "August",    "Town Green",                "Local artists, three-stage live music, food trucks"),
    ("Back to School Fair",           "August",    "Meadowbrook Park",          "School supplies giveaway, community games"),
    ("Harvest Festival",              "September", "Town Green",                "Apple picking, pumpkins, cider press, craft fair"),
    ("Halloween Haunted Trail",       "October",   "Fernwood Forest",           "Volunteer-run haunted trail, family-friendly version too"),
    ("Fall Foliage Run",              "October",   "Summit Trail System",       "5K and 10K run through peak fall foliage"),
    ("Holiday Tree Lighting",         "December",  "Town Green",                "Mayor lights the tree, carolers, hot cider"),
    ("New Year's Eve at the Inn",     "December",  "Numi Park Inn & Suites",    "Town celebration, live band, midnight countdown"),
    ("Library Book Sale",             "April/Oct", "Numi Park Public Library",  "Twice-yearly used book sale, all proceeds to library"),
    ("Town Hall Meeting",             "Monthly",   "Numi Park Town Hall",       "Open public meeting, first Tuesday of each month"),
]

PET_BREEDS = {
    "Dog":  ["Labrador Retriever","Golden Retriever","Border Collie","Beagle",
              "German Shepherd","Corgi","Dachshund","Poodle","Husky","Mixed Breed"],
    "Cat":  ["Domestic Shorthair","Maine Coon","Siamese","Tabby","Calico",
              "Persian","Ragdoll","Tuxedo","Orange Tabby","Mixed"],
    "Other":["Rabbit","Guinea Pig","Hamster","Parakeet","Cockatiel","Goldfish","Turtle"],
}

PET_NAMES = ["Buddy","Max","Bella","Luna","Charlie","Daisy","Cooper","Milo",
             "Lucy","Lola","Bear","Rocky","Molly","Duke","Zoe","Finn","Maggie",
             "Oliver","Chloe","Leo","Nala","Simba","Shadow","Pepper","Willow",
             "Gizmo","Patches","Tiger","Snowball","Biscuit","Maple","Acorn"]

VEHICLE_MAKES = {
    "Truck":  [("Ford","F-150"),("Chevrolet","Silverado"),("Ram","1500"),
               ("Toyota","Tacoma"),("GMC","Sierra")],
    "SUV":    [("Toyota","RAV4"),("Honda","CR-V"),("Subaru","Outback"),
               ("Jeep","Wrangler"),("Ford","Explorer"),("Subaru","Forester")],
    "Sedan":  [("Toyota","Camry"),("Honda","Accord"),("Ford","Fusion"),
               ("Subaru","Impreza"),("Hyundai","Elantra")],
    "Pickup": [("Ford","F-250"),("Chevrolet","Colorado"),("Toyota","Tundra")],
    "Van":    [("Honda","Odyssey"),("Chrysler","Pacifica"),("Toyota","Sienna")],
    "EV":     [("Tesla","Model 3"),("Tesla","Model Y"),("Chevy","Bolt"),
               ("Ford","Mustang Mach-E")],
}

COLORS = ["White","Black","Silver","Gray","Blue","Red","Green","Brown","Beige","Orange"]


# ══════════════════════════════════════════════════════════════════════════════
# GENERATORS
# ══════════════════════════════════════════════════════════════════════════════

def gen_households():
    rows = []
    hid  = 1
    for street in STREET_NAMES:
        num_on_street = random.randint(18, 55)
        for _ in range(num_on_street):
            htype = random.choices(
                ["Single Family", "Apartment", "Duplex", "Condo", "Mobile Home"],
                weights=[50, 25, 12, 10, 3]
            )[0]
            rows.append({
                "household_id":   f"HH{hid:04d}",
                "address":        f"{random.randint(1,499)*2} {street}",
                "street":         street,
                "neighborhood":   random.choice(NEIGHBORHOODS),
                "town":           TOWN,
                "state":          STATE,
                "zip_code":       ZIP_CODE,
                "housing_type":   htype,
                "bedrooms":       random.randint(1, 5),
                "year_built":     random.randint(1880, 2022),
                "monthly_rent_or_mortgage": round(random.uniform(800, 3200), 0),
                "owns_or_rents":  random.choice(["Owns","Owns","Owns","Rents"]),
            })
            hid += 1
            if hid > 1400: break
        if hid > 1400: break
    return rows[:1400]


def gen_residents(households):
    rows      = []
    job_pool  = JOBS * 5
    random.shuffle(job_pool)

    hh_ids = [h["household_id"] for h in households]
    rid    = 1

    while rid <= POP:
        hh    = random.choice(hh_ids)
        age   = random.choices(
            range(0, 95),
            weights=[max(1, 30 - abs(a - 10)) if a < 18
                     else max(1, 40 - abs(a - 38)) if a < 65
                     else max(1, 20 - abs(a - 72))
                     for a in range(95)]
        )[0]

        if age < 16:
            job_title, industry, sal_lo, sal_hi = "Student", "Education", 0, 0
        elif age >= 65 and random.random() < 0.55:
            job_title, industry, sal_lo, sal_hi = "Retired", "Retired", 0, 0
        else:
            job_title, industry, sal_lo, sal_hi = random.choice(JOBS)

        salary = 0 if sal_lo == 0 else round(random.uniform(sal_lo, sal_hi), -2)

        dob = date(YEAR - age, random.randint(1,12), random.randint(1,28))

        rows.append({
            "resident_id":    f"RES{rid:04d}",
            "first_name":     fake.first_name(),
            "last_name":      fake.last_name(),
            "date_of_birth":  dob.isoformat(),
            "age":            age,
            "gender":         random.choice(["Male","Female","Non-binary"]),
            "household_id":   hh,
            "town":           TOWN,
            "state":          STATE,
            "zip_code":       ZIP_CODE,
            "email":          fake.email(),
            "phone":          fake.phone_number(),
            "job_title":      job_title,
            "industry":       industry,
            "employer":       fake.company() if salary > 0 else "",
            "annual_salary":  salary,
            "years_in_town":  random.randint(0, age) if age > 0 else 0,
            "education":      random.choice(
                                ["High School","Some College","Associate's",
                                 "Bachelor's","Master's","Doctorate","Trade School"]
                              ) if age >= 18 else "K-12",
            "voter_registered": random.choice(["Yes","Yes","No"]) if age >= 18 else "No",
            "has_pet":        random.choice(["Yes","Yes","No"]),
        })
        rid += 1

    return rows


def gen_buildings():
    rows = []
    bid  = 1
    for btype, blist in BUILDING_TYPES.items():
        for name, address in blist:
            rows.append({
                "building_id":   f"BLD{bid:03d}",
                "name":          name,
                "type":          btype,
                "address":       address,
                "town":          TOWN,
                "state":         STATE,
                "zip_code":      ZIP_CODE,
                "year_built":    random.randint(1880, 2020),
                "floors":        random.randint(1, 4),
                "sq_footage":    random.randint(800, 40000),
                "parking_spots": random.randint(5, 200),
                "handicap_accessible": random.choice(["Yes","Yes","Yes","No"]),
                "notes":         "",
            })
            bid += 1
    return rows


def gen_businesses():
    rows = []
    for i, (name, btype, address, hours) in enumerate(BUSINESSES, 1):
        rows.append({
            "business_id":      f"BIZ{i:03d}",
            "name":             name,
            "type":             btype,
            "address":          address,
            "town":             TOWN,
            "state":            STATE,
            "zip_code":         ZIP_CODE,
            "phone":            fake.phone_number(),
            "hours":            hours,
            "owner":            f"{fake.first_name()} {fake.last_name()}",
            "employees":        random.randint(2, 35),
            "year_established": random.randint(1952, 2022),
            "accepts_cards":    "Yes",
            "yelp_rating":      round(random.uniform(3.2, 5.0), 1),
        })
    return rows


def gen_jobs(residents):
    rows = []
    employers_seen = {}
    for r in residents:
        if r["annual_salary"] > 0 and r["employer"]:
            key = r["employer"]
            if key not in employers_seen:
                employers_seen[key] = {
                    "job_id":         f"JOB{len(employers_seen)+1:04d}",
                    "employer":       key,
                    "job_title":      r["job_title"],
                    "industry":       r["industry"],
                    "employment_type":random.choice(["Full-Time","Full-Time","Part-Time","Contract"]),
                    "salary_min":     max(0, r["annual_salary"] - 10000),
                    "salary_max":     r["annual_salary"] + 15000,
                    "openings":       random.randint(0, 3),
                    "remote_ok":      random.choice(["Yes","No","Hybrid"]),
                    "posted_date":    (date(YEAR,1,1) + timedelta(days=random.randint(0,364))).isoformat(),
                    "town":           TOWN,
                    "state":          STATE,
                }
                rows.append(employers_seen[key])
    return rows


def gen_streets():
    rows = []
    for i, name in enumerate(STREET_NAMES, 1):
        stype = ("Avenue" if "Avenue" in name else
                 "Boulevard" if "Blvd" in name or "Boulevard" in name else
                 "Drive" if "Drive" in name else
                 "Road" if "Road" in name else
                 "Lane" if "Lane" in name else
                 "Court" if "Court" in name else
                 "Circle" if "Circle" in name else
                 "Way" if "Way" in name else "Street")
        rows.append({
            "street_id":       f"ST{i:02d}",
            "name":            name,
            "type":            stype,
            "neighborhood":    random.choice(NEIGHBORHOODS),
            "length_miles":    round(random.uniform(0.2, 2.8), 2),
            "speed_limit_mph": random.choice([15,25,25,25,35,35,45]),
            "lanes":           random.choice([1,2,2,2,4]),
            "has_sidewalk":    random.choice(["Yes","Yes","No"]),
            "has_bike_lane":   random.choice(["Yes","No","No"]),
            "paved":           random.choice(["Yes","Yes","Yes","Partial"]),
            "last_paved":      random.randint(2005, 2023),
            "streetlights":    random.choice(["Yes","Yes","No"]),
        })
    return rows


def gen_geography():
    rows = []
    for i, (name, gtype, location, desc) in enumerate(GEOGRAPHY, 1):
        rows.append({
            "geo_id":      f"GEO{i:02d}",
            "name":        name,
            "type":        gtype,
            "location":    location,
            "town":        TOWN,
            "state":       STATE,
            "description": desc,
            "acres":       round(random.uniform(2, 2800), 1) if gtype in ["Forest","Park","Lake"] else "",
            "elevation_ft":round(random.uniform(800, 3847), 0) if gtype in ["Mountain","Ridge","Bluff","Hill","Overlook"] else "",
            "public_access":"Yes" if gtype in ["Park","Trail","Lake","Overlook"] else random.choice(["Yes","Partial"]),
            "managed_by":  random.choice(["Town of Numi Park","State of Vermont","Private","Federal Forest Service"]),
        })
    return rows


def gen_animals(residents):
    rows    = []
    aid     = 1
    pet_res = [r for r in residents if r["has_pet"] == "Yes"]

    for r in pet_res:
        n_pets = random.choices([1,2,3], weights=[70,25,5])[0]
        for _ in range(n_pets):
            species = random.choices(["Dog","Cat","Other"], weights=[45,40,15])[0]
            if species in ("Dog","Cat"):
                breed = random.choice(PET_BREEDS[species])
            else:
                breed = random.choice(PET_BREEDS["Other"])
                species = breed

            rows.append({
                "animal_id":      f"ANM{aid:04d}",
                "name":           random.choice(PET_NAMES),
                "species":        species,
                "breed":          breed,
                "owner_id":       r["resident_id"],
                "owner_name":     f"{r['first_name']} {r['last_name']}",
                "age_years":      random.randint(0, 15),
                "weight_lbs":     round(random.uniform(2, 110), 1),
                "color":          random.choice(["Black","White","Brown","Golden","Gray",
                                                  "Tabby","Orange","Spotted","Brindle","Cream"]),
                "gender":         random.choice(["Male","Female"]),
                "spayed_neutered":random.choice(["Yes","Yes","No"]),
                "licensed":       random.choice(["Yes","Yes","No"]),
                "microchipped":   random.choice(["Yes","No"]),
                "vet_clinic":     "Green Valley Veterinary Clinic",
            })
            aid += 1

    # Wildlife log entries
    for i, (species, wtype, habitat, notes) in enumerate(WILDLIFE, 1):
        rows.append({
            "animal_id":      f"WLD{i:03d}",
            "name":           "N/A",
            "species":        species,
            "breed":          wtype,
            "owner_id":       "WILD",
            "owner_name":     "Wildlife",
            "age_years":      "",
            "weight_lbs":     "",
            "color":          "",
            "gender":         "",
            "spayed_neutered":"N/A",
            "licensed":       "N/A",
            "microchipped":   "N/A",
            "vet_clinic":     notes,
        })

    return rows


def gen_vehicles(residents):
    rows = []
    vid  = 1
    for r in residents:
        if r["age"] < 16:
            continue
        if random.random() < 0.85:
            n_vehicles = random.choices([1,2,3], weights=[60,32,8])[0]
            for _ in range(n_vehicles):
                vtype = random.choice(list(VEHICLE_MAKES.keys()))
                make, model = random.choice(VEHICLE_MAKES[vtype])
                year = random.randint(1998, 2024)
                rows.append({
                    "vehicle_id":    f"VEH{vid:05d}",
                    "owner_id":      r["resident_id"],
                    "owner_name":    f"{r['first_name']} {r['last_name']}",
                    "make":          make,
                    "model":         model,
                    "year":          year,
                    "type":          vtype,
                    "color":         random.choice(COLORS),
                    "plate":         fake.license_plate(),
                    "state":         STATE,
                    "insured":       random.choice(["Yes","Yes","Yes","No"]),
                    "registered":    random.choice(["Yes","Yes","No"]),
                    "annual_miles":  random.randint(3000, 28000),
                })
                vid += 1
    return rows


def gen_events():
    rows = []
    for i, (name, month, location, desc) in enumerate(EVENTS, 1):
        rows.append({
            "event_id":       f"EVT{i:02d}",
            "name":           name,
            "month":          month,
            "location":       location,
            "town":           TOWN,
            "description":    desc,
            "organizer":      random.choice(["Town of Numi Park","Volunteer Committee",
                                              "Chamber of Commerce","School District",
                                              "Parks & Recreation Dept"]),
            "expected_attendance": random.randint(50, 2000),
            "free_admission": random.choice(["Yes","Yes","No"]),
            "annual_event":   random.choice(["Yes","Yes","No"]),
        })
    return rows


def gen_emergency_services(residents):
    rows = []
    eid  = 1
    incident_types = {
        "Police": ["Traffic Stop","Noise Complaint","Suspicious Activity","Theft Report",
                   "Domestic Disturbance","Vandalism","Welfare Check","Vehicle Accident"],
        "Fire":   ["Structure Fire","Brush Fire","Vehicle Fire","Smoke Investigation",
                   "CO Alarm","Electrical Issue","False Alarm","Assist EMS"],
        "EMS":    ["Medical Emergency","Fall","Chest Pain","Difficulty Breathing",
                   "Vehicle Accident","Allergic Reaction","Stroke","Overdose"],
    }

    start = date(YEAR, 1, 1)
    for _ in range(1200):
        dept    = random.choice(["Police","Fire","EMS"])
        itype   = random.choice(incident_types[dept])
        inc_date = start + timedelta(days=random.randint(0, 364))
        hour    = random.randint(0, 23)
        minute  = random.randint(0, 59)
        rows.append({
            "incident_id":        f"INC{eid:05d}",
            "date":               inc_date.isoformat(),
            "time":               f"{hour:02d}:{minute:02d}",
            "department":         dept,
            "incident_type":      itype,
            "street":             random.choice(STREET_NAMES),
            "neighborhood":       random.choice(NEIGHBORHOODS),
            "town":               TOWN,
            "units_responded":    random.randint(1, 4),
            "response_time_min":  round(random.uniform(2, 18), 1),
            "resolved":           random.choice(["Yes","Yes","Yes","Pending"]),
            "report_filed":       random.choice(["Yes","No"]),
        })
        eid += 1

    return sorted(rows, key=lambda x: x["date"])


def gen_utilities(households):
    rows = []
    for hh in households:
        rows.append({
            "utility_id":         f"UTL{hh['household_id'][2:]}",
            "household_id":       hh["household_id"],
            "address":            hh["address"],
            "water_provider":     "Numi Park Water Dept",
            "monthly_water_gal":  random.randint(2000, 12000),
            "monthly_water_cost": round(random.uniform(25, 120), 2),
            "electric_provider":  "Green Ridge Electric",
            "monthly_kwh":        random.randint(400, 2200),
            "monthly_electric_cost": round(random.uniform(60, 280), 2),
            "heating_fuel":       random.choice(["Natural Gas","Oil","Electric","Propane","Wood Pellet"]),
            "monthly_heat_cost":  round(random.uniform(40, 320), 2),
            "internet_provider":  random.choice(["VT Fiber","Spectrum","Satellite","None"]),
            "internet_speed_mbps":random.choice([0, 25, 100, 200, 500, 1000]),
            "trash_pickup_day":   random.choice(["Monday","Tuesday","Wednesday","Thursday","Friday"]),
            "recycling_pickup_day": random.choice(["Monday","Tuesday","Wednesday","Thursday","Friday"]),
            "solar_panels":       random.choice(["Yes","No","No","No"]),
        })
    return rows


# ══════════════════════════════════════════════════════════════════════════════
# WRITE CSV
# ══════════════════════════════════════════════════════════════════════════════

def write(path, rows):
    if not rows:
        print(f"  (skipped — no rows) {path}")
        return
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"  {len(rows):>6,} rows  →  {path}")


# ══════════════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════════════

def main():
    print(f"\nGenerating data for {TOWN}, {STATE} — population {POP:,}\n")

    print("Households...")
    households = gen_households()
    write("households.csv", households)

    print("Residents...")
    residents = gen_residents(households)
    write("residents.csv", residents)

    print("Buildings...")
    write("buildings.csv", gen_buildings())

    print("Businesses...")
    write("businesses.csv", gen_businesses())

    print("Jobs...")
    write("jobs.csv", gen_jobs(residents))

    print("Streets...")
    write("streets.csv", gen_streets())

    print("Geography...")
    write("geography.csv", gen_geography())

    print("Animals...")
    write("animals.csv", gen_animals(residents))

    print("Vehicles...")
    write("vehicles.csv", gen_vehicles(residents))

    print("Events...")
    write("events.csv", gen_events())

    print("Emergency services...")
    write("emergency_services.csv", gen_emergency_services(residents))

    print("Utilities...")
    write("utilities.csv", gen_utilities(households))

    print(f"\nDone — 12 CSVs generated for {TOWN}.")


if __name__ == "__main__":
    main()