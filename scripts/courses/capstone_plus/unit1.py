"""Capstone Design (AERO 490), Unit 1 sample: the two example designs and the text of the unit. English. Written by Saving Planets.

One source for the page (build_unit1.py), the quiz bank and the two workbooks (workbooks.py). checks_unit1.py works every number out again
without this file. Values that are not from a named source are sample values.
"""
from math import ceil, pi, radians, sqrt, tan

SEH1, SEH2, SEHC = ('https://www.nasa.gov/reference/4-1-stakeholder-expectations-definition/', 'https://www.nasa.gov/reference/4-2-technical-requirements-definition',
                    'https://nasa.gov/reference/appendix-c-how-to-write-a-good-requirement')
P107 = 'https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-107'
AIM = 'https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap11_section_2.html'
CDS = 'https://www.nasa.gov/wp-content/uploads/2018/01/cubesatdesignspecificationrev14_12022-02-09.pdf'
FCC = 'https://www.federalregister.gov/documents/2024/08/09/2024-17093/space-innovation-mitigation-of-orbital-debris-in-the-new-space-age'
USGS = 'https://www.usgs.gov/centers/whcmsc/science/aerial-imaging-and-mapping'
NBR = 'https://www.usgs.gov/landsat-missions/landsat-normalized-burn-ratio'
BAER = 'https://burnseverity.cr.usgs.gov/baer/node/2245'
MTBS = 'https://mtbs.gov/project-overview'
CSLI = 'https://www.nasa.gov/kennedy/launch-services-program/cubesat-launch-initiative/announcement-of-partnership-opportunity-for-cubesat-launch-initiative/'
WEB = {
    SEH1: ('National Aeronautics and Space Administration', 'n.d.', '4.1 Stakeholder expectations definition', '. NASA Systems Engineering Handbook'),
    SEH2: ('National Aeronautics and Space Administration', 'n.d.', '4.2 Technical requirements definition', '. NASA Systems Engineering Handbook'),
    SEHC: ('National Aeronautics and Space Administration', 'n.d.', 'Appendix C: How to write a good requirement', '. NASA Systems Engineering Handbook'),
    P107: ('Federal Aviation Administration', '2026', 'Small unmanned aircraft systems, 14 C.F.R. part 107', '. eCFR'),
    AIM: ('Federal Aviation Administration', 'n.d.', 'Small unmanned aircraft system (sUAS)', '. Aeronautical Information Manual, Chapter 11, Section 2'),
    CDS: ('The CubeSat Program, Cal Poly San Luis Obispo', '2022, February', 'CubeSat design specification (1U–12U), Rev. 14.1', ''),
    FCC: ('Federal Communications Commission', '2024, August 9', 'Space innovation; mitigation of orbital debris in the new space age', '. Federal Register'),
    USGS: ('U.S. Geological Survey, Woods Hole Coastal and Marine Science Center', '2018, September 24', 'Aerial imaging and mapping', ''),
    NBR: ('U.S. Geological Survey', 'n.d.', 'Landsat normalized burn ratio', ''),
    BAER: ('U.S. Geological Survey & USDA Forest Service', 'n.d.', 'Burned area emergency response: Background, products and applications', ''),
    MTBS: ('Monitoring Trends in Burn Severity', 'n.d.', 'Project overview', ''),
    CSLI: ('National Aeronautics and Space Administration', '2026, October 29', 'Announcement of Partnership Opportunity for CubeSat Launch Initiative', ''),
}

# ------------------------------------------------------------------------------------------------ the first numbers
D = dict(length=1500.0, width=600.0, height=100.0, pixel=3.9e-6, focal=0.016, px=6000, overlap=0.70, speed=18.0, turn=200.0, extra=6.0, reserve=0.20,
         need_gsd=3.0, need_time=40.0)
D['gsd'] = D['height'] * D['pixel'] / D['focal'] * 100                       # cm
D['swath'] = D['gsd'] / 100 * D['px']                                        # m
D['spacing'] = D['swath'] * (1 - D['overlap'])
D['lines'] = ceil(D['width'] / D['spacing']) + 1
D['path'] = D['lines'] * D['length'] + (D['lines'] - 1) * D['turn']          # m
D['survey'] = D['path'] / D['speed'] / 60                                    # min
D['flight'] = D['survey'] + D['extra']
D['time'] = D['flight'] / (1 - D['reserve'])
D['mass'] = [('Airframe', 1.70), ('Motor, propeller and controller', 0.55), ('Battery', 1.30), ('Camera and mount', 0.50), ('Autopilot, radio and wiring', 0.30)]
D['est'], D['alloc'] = round(sum(m for _, m in D['mass']), 2), 5.0

S = dict(height=500.0, pixel=15e-6, focal=0.135, px=640, scar=200.0, look=25.0, bands=2, bits=12, scenes=20, need_gsd=60.0, need_visit=10.0,
         mu=398600.4418, earth=6378.137, around=40075.0)
S['gsd'] = S['height'] * 1000 * S['pixel'] / S['focal']                      # m
S['swath'] = S['gsd'] * S['px'] / 1000                                       # km
S['pixels'] = S['scar'] * 1e4 / S['gsd'] ** 2
S['period'] = 2 * pi * sqrt((S['earth'] + S['height']) ** 3 / S['mu']) / 60  # min
S['orbits'] = 1440 / S['period']
S['apart'] = S['around'] / S['orbits']                                       # km between day passes at the equator
S['reach'] = 2 * S['height'] * tan(radians(S['look']))
S['visit'] = S['apart'] / S['reach']                                         # days, at best
S['scene'] = S['px'] ** 2 * S['bands'] * S['bits'] / 1e6                     # Mbit
S['day'] = S['scene'] * S['scenes']
S['mass'] = [('Structure', 0.75), ('Solar panels and battery', 1.15), ('Camera', 1.00), ('Radio and antennas', 0.35), ('Computer', 0.20), ('Pointing system', 0.65), ('Wiring', 0.20)]
S['est'], S['alloc'], S['limit'] = round(sum(m for _, m in S['mass']), 2), 5.0, 6.0
margin = lambda a, e: (a - e) / e  # noqa: E731
pct = lambda x: f'{100 * x:.1f}%'  # noqa: E731

# ------------------------------------------------------------------------------------------------ the two example missions
DRONE = dict(
 key='drone', name='Drone', title='Shoreline-survey drone', file='Capstone_Workbook_Drone.xlsx',
 need='After a storm, a coastal county has to know how much sand its beach lost before it can decide where to repair dunes. Ground crews need days for this, and part of the beach may be closed.',
 mission='The beach managers of a coastal county need a height map of 1.5 km of shoreline within a day after a storm, so that they can decide where dunes need repair first.',
 goals=['Show where the beach got higher or lower, and by how much.', 'Give the map to the managers while it can still change the decision.', 'Do it without harm to people, birds or the beach.'],
 people=[('Beach managers (they use the map)', 'A map they can trust, within a day'), ('Coastal scientists', 'The same method after every storm, so that maps can be compared'),
         ('People on and near the beach', 'Safety, privacy and quiet'), ('Wildlife officers', 'Distance from nesting birds'), ('Aviation regulator', 'Its rules are followed'),
         ('Flight crew', 'A drone that is simple to check, launch and land'), ('County budget office', 'A cost it can plan for')],
 conops=['A storm passes. The managers ask for a survey and close the beach section.', 'The crew checks weather, airspace, nesting areas and the drone.',
         f'The drone flies {D["lines"]} parallel lines over the site and takes overlapping pictures. The crew can see it all the time.', 'It lands, and the crew checks the pictures before it leaves.',
         'Software turns the pictures into a height map, which is compared with the last one.', 'The managers get the map within 24 hours. The battery and the data are stored safely.'],
 bad='The control link is lost during a line. The drone waits 5 seconds, returns to its launch point and lands.',
 moe=[('Smallest height change the map shows', '20 cm'), ('Time from landing to a finished map', '24 h'), ('Site covered in one flight', '0.90 km²'), ('People or nesting birds disturbed', '0')],
 reqs=[
  ('D-1', 'The drone shall photograph a site 1.5 km long and 600 m wide in one flight.', 'Mission', 'The part of the beach that the managers ask about', 'Demonstration'),
  ('D-2', 'The camera shall give a ground sample distance of 3.0 cm or less from 100 m above the ground.', 'Goal 1', 'Several pixels are needed across a 20 cm change', 'Test'),
  ('D-3', 'The height map shall show height changes of 20 cm or more.', 'Goal 1', 'Smaller changes do not alter a repair decision', 'Analysis'),
  ('D-4', 'The drone shall fly for at least 40 min at 18 m/s in still air on one battery charge.', 'D-1', 'First numbers: 36.8 min with a 20% reserve', 'Test'),
  ('D-5', 'The drone shall complete a survey in steady winds of up to 5 m/s.', 'Goal 2', 'It is often windy the day after a storm. In the worst direction the battery time grows to 39.6 min, still within D-4', 'Test'),
  ('D-6', 'The drone shall stay at or below 120 m above the ground.', 'Regulator', 'The U.S. limit is 400 ft, which is 121.9 m', 'Demonstration'),
  ('D-7', 'The drone shall have a takeoff mass of 5.0 kg or less.', 'Flight crew', 'Two people can carry it over sand. The U.S. small-drone limit is 55 lb (24.9 kg)', 'Inspection'),
  ('D-8', 'The flight crew shall be able to see the drone without binoculars during the whole flight.', 'Regulator', 'U.S. rule on visual line of sight', 'Demonstration'),
  ('D-9', 'The drone shall return to its launch point and land after 5 s without a control link.', 'People nearby', 'The bad day in the mission story', 'Test'),
  ('D-10', 'The drone shall stay at least 100 m (TBR) from marked nesting areas.', 'Wildlife officers', 'To be confirmed with the officers of the site', 'Demonstration'),
  ('D-11', 'The team shall deliver the height map within 24 h after landing.', 'Goal 2', 'Repairs are planned the next day', 'Demonstration'),
  ('D-12', 'The team shall delete every picture that shows a recognizable person within 7 days (TBR).', 'People nearby', 'Privacy. To be confirmed with the county', 'Inspection')],
 conflict='D-1 and D-8 pull against each other. From the middle of the long side, the far corners are √(750² + 600²) = 960 m away. A small drone is hard to see at that distance. Do not hide such a conflict. Write it down now, and let Unit 2 compare ways out: a second observer, two shorter flights or a smaller site.',
)
SAT = dict(
 key='satellite', name='Small satellite', title='Wildfire-scar satellite', file='Capstone_Workbook_Satellite.xlsx',
 need='After a wildfire, bare slopes can wash away with the first heavy rain. In remote regions, nobody may know how large the burned area is, or whether plants are coming back.',
 mission='Land managers in remote regions need a map of each large wildfire scar every ten days, so that they can protect bare slopes and see whether plants are coming back.',
 goals=['Show the edge of each scar and how it changes.', 'Come back often enough to follow the recovery.', 'Leave no debris in orbit.'],
 people=[('Land managers (they use the maps)', 'Clear maps, often enough to act on'), ('Fire scientists', 'Measurements that can be compared with Landsat'), ('People living below burned slopes', 'Early warning of danger'),
         ('Launch provider', 'A satellite that fits the dispenser and does no harm'), ('Radio and debris regulator', 'A license, and an orbit that is cleaned up'), ('Operators', 'A satellite that survives a fault on its own until the next contact'),
         ('Funder', 'A cost and a date it can plan for')],
 conops=['The satellite rides to orbit switched off inside its dispenser.', 'After release it waits, opens its panels and antennas, and then calls home.', 'The team checks each part in the first weeks.',
         'On each day pass it turns to the listed scars and takes one picture in each color band.', 'It sends the pictures down over a ground station. Software turns them into scar maps.', 'At the end of the mission it is switched off, comes down and burns up in the atmosphere.'],
 bad='The battery runs low. The satellite turns off its camera, points its panels at the Sun and waits for help from the ground.',
 moe=[('Smallest scar that can be mapped', '200 ha'), ('Longest wait between two chances to take a picture', '10 days'), ('Pictures sent home each day', '20'), ('Time in orbit after the mission', '5 years')],
 reqs=[
  ('S-1', 'The satellite shall map wildfire scars of 200 ha or more.', 'Goal 1', 'Close to the 500 acres (202 ha) that the U.S. burn-severity program uses in the east', 'Analysis'),
  ('S-2', 'The camera shall give a ground sample distance of 60 m or less straight down from the operating height.', 'S-1', 'A 200 ha scar then covers more than 500 pixels', 'Test'),
  ('S-3', 'The camera shall measure one near-infrared band and one shortwave-infrared band near 1.6 µm (TBR).', 'Goal 1', 'Healthy plants and burned ground differ in these bands. About 2.2 µm is preferred, but it needs a more demanding detector', 'Test'),
  ('S-4', 'The satellite shall have a chance to photograph any site between 60° north and 60° south at least every 10 days.', 'Goal 2', 'Fast enough to follow new growth', 'Analysis'),
  ('S-5', 'The satellite shall send at least 20 pictures to the ground each day.', 'Goal 2', 'Sample need: 200 scars every 10 days', 'Test'),
  ('S-6', 'The satellite shall have a launch mass of 5.0 kg or less.', 'Launch provider', 'Our own target, below the 6.00 kg limit for a 3U CubeSat', 'Inspection'),
  ('S-7', 'The satellite shall fit a 3U dispenser as drawn in the CubeSat Design Specification, Rev. 14.1.', 'Launch provider', 'It must slide out freely', 'Inspection'),
  ('S-8', 'The satellite shall wait at least 30 min after release before it opens panels or antennas.', 'Launch provider', 'CubeSat Design Specification 2.4.4', 'Test'),
  ('S-9', 'The satellite shall wait at least 45 min after release before it transmits.', 'Launch provider', 'CubeSat Design Specification 2.4.5', 'Test'),
  ('S-10', 'The satellite shall leave orbit within 5 years after its mission ends.', 'Goal 3', 'U.S. rule for satellites below 2,000 km', 'Analysis'),
  ('S-11', 'The satellite shall switch to a safe mode within 60 s when its battery falls below 30% (TBR).', 'Operators', 'The bad day in the mission story', 'Test'),
  ('S-12', 'The satellite shall work in orbit for at least 2 years.', 'Fire scientists', 'Two growing seasons after a fire', 'Analysis')],
 conflict='S-2 and S-4 pull against each other. A camera that sees fine detail sees a narrow strip, here 35.6 km. The satellite can reach more places if it looks sideways, but at 25° each pixel stretches to about 68 m on the ground. That is why S-2 says “straight down”. Unit 2 compares the ways out, and Unit 3 fixes the orbit.',
)
PROJECTS = (DRONE, SAT)
