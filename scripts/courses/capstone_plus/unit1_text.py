"""Capstone Design, Unit 1 sample: lesson text, practice, quiz and flashcards. Numbers come from unit1.py; checks_unit1.py checks the printed page."""
OBJECTIVES = [
    'State a real need and turn it into a one-sentence mission statement.',
    'List the people a mission serves or affects, and what each of them needs.',
    'Describe how the mission runs from start to finish, including one bad day.',
    'Choose measures that show whether the mission succeeds.',
    'Work out the first numbers that a requirement rests on.',
    'Write 10 to 15 requirements that can be checked, each with a source and a reason.',
    'Set a mass budget and say how much margin it has.',
    'Agree on how you will work, alone or in a team.',
]
CONCEPTS = [
    'Pick one project and keep it for all ten units: a shoreline-survey drone or a wildfire-scar satellite. Both ask for the same skills and about the same work.',
    'Start with the need, not the vehicle. “We need a drone” is a solution. “We need to know how much sand the beach lost” is a need.',
    'A requirement says what the system must do, how well, and how you will check it. The word “shall” marks a requirement. NASA’s handbook uses “should” for a goal and “will” for a fact.',
    'Every requirement needs a source above it: a goal, a person or a rule. A requirement without a source is probably not needed.',
    'Some numbers are not known yet. Mark them TBR (to be resolved), say who will settle them and by when, and carry on.',
    'Margin is the room between your estimate and your limit. Estimates almost always grow, so start with room to spare.',
]
EQS = [
    (r'\text{Margin}=\frac{A-E}{E}', 'Margin: allocation A compared with estimate E'),
    (r'\text{GSD}=\frac{H\,p}{f}', 'Ground sample distance: the ground that one pixel covers, from height H, pixel size p and focal length f'),
    (r'N=\left\lceil\frac{W}{s(1-o)}\right\rceil+1', 'Survey lines for a site of width W, with picture width s and overlap o. The brackets ⌈ ⌉ mean: round up'),
    (r't_{total}=\frac{t_{flight}}{1-r}', 'Battery time when a share r of the charge stays in reserve'),
]
# question, steps, answer
WORKED = [
    ('Drone. A camera has pixels of 3.9 µm, a 16 mm lens and pictures 6,000 pixels wide. The drone flies 100 m above a beach (sample values). How much ground does one pixel cover, and how wide is a picture?',
     ['Use the same unit everywhere: 3.9 µm = 3.9 × 10⁻⁶ m and 16 mm = 0.016 m.', 'GSD = 100 × 3.9 × 10⁻⁶/0.016 = 0.0244 m.', 'Width: 6,000 × 0.0244 m = 146 m.'],
     '2.4 cm per pixel, and a picture 146 m wide. The requirement of 3.0 cm is met with 23% margin.'),
    ('Drone. The site is 1,500 m long and 600 m wide. Pictures are 146.25 m wide and overlap sideways by 70%. The drone flies at 18 m/s and needs 200 m for each turn (sample values). How long does the survey take?',
     ['Distance between lines: 146.25 × (1 − 0.70) = 43.9 m.', 'Lines: 600/43.9 = 13.7, round up to 14 gaps, so 15 lines.', 'Path: 15 × 1,500 + 14 × 200 = 25,300 m.', 'Time: 25,300/18 = 1,406 s.'],
     '23.4 minutes on the lines and turns.'),
    ('Drone. Add 6 minutes for climb and landing to a 23.4-minute survey, and keep 20% of the battery in reserve (sample values). What flight time should the requirement ask for?',
     ['Flight: 23.4 + 6 = 29.4 min.', 'This may use only 80% of the charge: 29.4/0.80 = 36.8 min.', 'Round up to a number that leaves some room.'],
     'At least 40 minutes. That is 8.7% more than the 36.8 minutes needed. Early in a design this is thin, so it goes on the watch list.'),
    ('Satellite. A camera has pixels of 15 µm, a 135 mm lens and pictures 640 pixels wide. It flies 500 km up (sample values). How much ground does one pixel cover, how wide is a picture, and how many pixels cover a scar of 200 ha?',
     ['GSD = 500,000 × 15 × 10⁻⁶/0.135 = 55.6 m.', 'Width: 640 × 55.6 m = 35.6 km.', '200 ha = 2,000,000 m². Pixels: 2,000,000/55.56² = 648.'],
     '55.6 m per pixel, a strip 35.6 km wide, and about 650 pixels on the scar. The requirement of 60 m is met with 8.0% margin.'),
    ('Satellite. At 500 km a satellite circles Earth in 94.6 minutes and passes over the day side once each time. It can look 25° to either side. The equator is 40,075 km long. How often, at best, can it photograph a site on the equator? Treat the ground as flat.',
     ['Orbits each day: 1,440/94.6 = 15.2.', 'Distance between day passes at the equator: 40,075/15.2 = 2,633 km.', 'Reach to both sides: 2 × 500 × tan 25° = 466 km.', 'Days to fill the gap: 2,633/466 = 5.6.'],
     'About every 6 days if the passes fall evenly. The requirement of 10 days leaves room for passes that fall badly. Clouds are not counted here; Unit 5 adds them.'),
    ('Both. A drone is estimated at 4.35 kg and a satellite at 4.30 kg. Each has an allocation of 5.0 kg (sample values). What margins do they have?',
     ['Drone: (5.0 − 4.35)/4.35 = 0.149.', 'Satellite: (5.0 − 4.30)/4.30 = 0.163.'],
     '14.9% for the drone and 16.3% for the satellite.'),
]
TRYIT = [
    ('Your drone must resolve 2.0 cm per pixel. The camera has 3.9 µm pixels and a 16 mm lens (sample values). How high may it fly?',
     'Solve GSD = Hp/f for the height H.', ['H = GSD × f/p.', 'H = 0.020 × 0.016/(3.9 × 10⁻⁶) = 82 m.'],
     'At most 82 m. Lower flight gives finer pictures, but each picture is narrower, so the drone needs more lines and more battery.'),
    ('Rewrite this so that it can be checked: “The satellite shall quickly send a large amount of data and be easy to operate.”',
     'It hides three wishes. Which words have no number?', ['“Quickly”, “large” and “easy” cannot be checked.', 'Split it into single requirements.', 'Give each one a number and a way to check it.'],
     'For example: “The satellite shall send at least 20 pictures to the ground each day (test).” And: “One operator shall be able to plan a day of pictures in 30 minutes or less (demonstration).”'),
    ('A satellite part is estimated at 0.90 kg and gets 1.10 kg. After a first test the estimate rises to 1.02 kg (sample values). How much margin is left?',
     'Compare the allocation with the new estimate.', ['Before: (1.10 − 0.90)/0.90 = 22.2%.', 'After: (1.10 − 1.02)/1.02 = 7.8%.'],
     '7.8%, down from 22.2%. The part still fits, but most of the room is gone. Find out why it grew before you give it more.'),
    ('A beach manager says: “I need a drone with a thermal camera.” What do you ask before you write a requirement?',
     'She named a solution. What decision does she have to make?', ['Ask what she must decide, and by when.', 'Ask what she would need to see to decide it.', 'Write the need, and leave the camera open.'],
     'Ask what the pictures are for. If she wants to find people lost at night, a thermal camera fits. If she wants to know how much sand is gone, it does not. The need decides, not the gadget.'),
]
PRACTICE = [
    ('Is “The drone shall be lightweight and robust” a good requirement? Why?', 'No. It holds two wishes, and neither has a number. Give one mass limit and one load or drop test instead.'),
    ('A camera has 5.0 µm pixels and a 100 mm lens, and it flies 400 km up (sample values). Find its ground sample distance.', '400,000 × 5.0 × 10⁻⁶/0.100 = 20 m.'),
    ('A flight needs 24 minutes and must end with 25% of the battery left (sample values). For how many minutes must the full battery last?', '24/(1 − 0.25) = 32 minutes.'),
    ('An allocation is 2.40 kg and the estimate is 2.00 kg (sample values). What is the margin?', '(2.40 − 2.00)/2.00 = 20%.'),
    ('Name one person who never uses a survey drone but still has a say in it, and what that person needs.', 'For example, someone who lives next to the beach. That person needs safety, privacy and quiet.'),
    ('Which way of checking fits “The satellite shall have a launch mass of 5.0 kg or less”?', 'Inspection: put the finished satellite on a scale and read it.'),
]
MISC = [
    ('A mission statement names the vehicle.', 'It names who needs what and why. The vehicle comes later, and you should be able to change it.'),
    ('More requirements make a better design.', 'Each one costs money and closes a door. Keep those that trace to a goal, a person or a rule.'),
    ('An unknown number should be left out.', 'Write your best value and mark it TBR. A gap that nobody can see is worse than an open question.'),
    ('Margin is waste.', 'Margin pays for what you do not know yet. You use it up as the design becomes certain.'),
]
CHARTER = [
    'Who does what, or, if you work alone, who reviews your work. Ask a friend, a teacher or a classmate.',
    'When you meet or work, and for how long each week.',
    'Where the one current version of the workbook lives.',
    'How you settle a disagreement: go back to the requirement, then to the measures of success.',
    'What you will learn that no course taught you. Note each new skill and where you learned it in the learning log.',
]
RUBRIC = [
    ('Need and mission', 'Names a user, a need and a reason', 'Also says which decision depends on it, and leaves the vehicle open'),
    ('People', 'At least five, with one need each', 'Includes people who are affected but never use the system'),
    ('Mission story', 'Start to finish in five to seven steps', 'Also covers one bad day and what happens at the end'),
    ('Requirements', '10 to 15, each with “shall”, a number or a named standard, a source and a way to check it', 'Also a reason for each, open values marked TBR, and one conflict pointed out'),
    ('First numbers', 'Every number worked out, with units', 'Also checked a second way, and the weakest assumption named'),
    ('Mass budget', 'All main parts listed, margin worked out', 'Also says which part is most likely to grow, and why'),
]
SAMPLE = [
    ('Acceptable', '“Fire managers need maps of burned areas from space so that they can see where the fire was.” It has a user, a need and a reason. But it already chose space, and it does not say what the managers will do with the map.'),
    ('Excellent', '“Land managers in remote regions need a map of each large wildfire scar every ten days, so that they can protect bare slopes and see whether plants are coming back.” It gives a rate, names the decision and leaves the vehicle open.'),
]
GLOSS = [
    ('Mission statement', 'One sentence that says who needs what, and why.'), ('Concept of operations', 'The story of how a mission runs, from its start to its end.'),
    ('Measure of effectiveness', 'A number that tells the users whether the mission succeeded.'), ('Traceability', 'The link from each requirement up to its source and down to its proof.'),
    ('TBR', 'To be resolved: a value that is written down but still has to be confirmed.'), ('Rationale', 'The reason a requirement exists, written next to it.'),
    ('Ground sample distance', 'The width of ground that one pixel of a picture covers.'), ('Overlap', 'The share of a picture that the next picture also shows.'),
    ('Revisit time', 'The time between two chances to photograph the same place.'), ('Mass budget', 'A list of the mass of every part, compared with a limit.'),
    ('Shortwave infrared', 'Light with a longer wavelength than near infrared. Burned ground is bright in it.'), ('Dispenser', 'The box that carries a CubeSat to orbit and pushes it out.'),
]
QUIZ = [
    ('Which sentence states a need and not a solution?', 'Managers must know how much sand a beach lost', 'We must buy a drone with a long wing', 'The satellite should carry two cameras', 'The team wants to use a new battery type', 'It says what someone has to know. The other three already chose the answer.'),
    ('In NASA’s handbook, which word marks a requirement?', 'Shall', 'Should', 'Will', 'Might', '“Should” marks a goal, and “will” states a fact.'),
    ('What does a mission statement say?', 'Who needs what, and why', 'Which parts the vehicle has', 'How much each part weighs', 'Which company builds it', 'It stays true even if the design changes.'),
    ('A requirement has no goal, person or rule above it. What does that suggest?', 'It may not be needed', 'It is the most important one', 'It needs a larger number', 'It belongs in the budget', 'Every requirement should trace to a source.'),
    ('Which of these requirements can be checked as it is written?', 'The drone shall have a takeoff mass of 5.0 kg or less', 'The drone shall be as light as possible', 'The drone shall be easy to carry', 'The drone shall have a suitable mass', 'The requirement that the drone have a takeoff mass of 5.0 kg or less gives a limit that a scale can test.'),
    ('What does TBR next to a number mean?', 'The value still has to be confirmed', 'The value was tested by a robot', 'The value is too big to reach', 'The value may be ignored', 'It stands for “to be resolved”.'),
    ('An allocation is 6.0 kg and the estimate is 5.0 kg. The margin, (A − E)/E, is…', '20%', '16.7%', '1.0%', '83%', '(6.0 − 5.0)/5.0 = 0.20.'),
    ('A part has a margin of 10% on an estimate of 3.0 kg. Its allocation is…', '3.3 kg', '3.1 kg', '2.7 kg', '4.0 kg', '3.0 × 1.10 = 3.3.'),
    ('A camera flies twice as high with the same lens and pixels. The ground that one pixel covers…', 'doubles', 'halves', 'stays the same', 'becomes four times as wide', 'Ground sample distance is Hp/f, so it grows with the height H.'),
    ('A camera 100 m up has 4.0 µm pixels and a 20 mm lens. Its ground sample distance is…', '2.0 cm', '0.8 cm', '5.0 cm', '20 cm', '100 × 4.0 × 10⁻⁶/0.020 = 0.020 m.'),
    ('A flight takes 30 minutes and 25% of the battery must be left at the end. The full battery must last at least…', '40 minutes', '37.5 minutes', '30 minutes', '55 minutes', '30/(1 − 0.25) = 40.'),
    ('A survey site is 400 m wide and the flight lines are 50 m apart. With a line on both edges, how many lines are needed?', '9', '8', '7', '10', '400/50 = 8 gaps, and 8 gaps have 9 lines.'),
    ('Under the U.S. rules for small drones (14 CFR Part 107), the usual height limit above the ground is…', '400 feet', '1,000 feet', '100 feet', '4,000 feet', 'That is about 122 m. The rule has an exception near tall structures.'),
    ('How do you verify that a finished satellite weighs 5.0 kg or less?', 'Inspection: put it on a scale', 'Analysis: ask three experts', 'Demonstration: fly it once', 'No check is needed for mass', 'Weighing is a direct look at a property.'),
    ('What belongs in a concept of operations?', 'The steps of the mission from start to end', 'The wages of the team members', 'The list of every bolt', 'The marketing plan', 'It is the story of how the system will be used.'),
    ('Why should a mission story include a bad day?', 'It shows requirements that a good day hides', 'It makes the report longer', 'It proves that the mission will fail', 'It replaces the safety work', 'For example, losing the control link leads to a return-home requirement.'),
    ('A CubeSat waits 45 minutes after release before it transmits. Where does this requirement come from?', 'The CubeSat Design Specification', 'The color of the solar panels', 'The size of the camera', 'The users of the pictures', 'The specification sets rules that protect the launch and the other satellites.'),
    ('Two requirements pull against each other. What should you do first?', 'Write the conflict down and compare ways out', 'Delete the newer requirement', 'Hide it until the final review', 'Give both a larger margin', 'A conflict that everyone can see can be solved early, when changes are cheap.'),
    ('Who counts as a stakeholder of a beach-survey drone?', 'Anyone who uses it or is affected by it', 'Only the person who pays', 'Only the pilot', 'Only the engineers', 'Neighbors and wildlife officers count too.'),
    ('Which is a measure of effectiveness for a mission that maps wildfire scars?', 'The smallest scar that the maps can show', 'The number of screws in the camera', 'The length of the project report', 'The color of the scar maps', 'It tells the users whether the mission does its job.'),
]
CARDS = [
    ('How does a need differ from a solution?', 'A need says what someone must know or do. A solution says how. Write the need first.'), ('“Shall”', 'Marks a requirement that must be checked.'),
    ('“Should” and “will”', 'In NASA’s handbook, “should” is a goal and “will” is a fact.'), ('Stakeholder', 'Anyone who uses the system, pays for it, regulates it or is affected by it.'),
    ('Mission statement', 'Who needs what, and why, in one sentence.'), ('Concept of operations', 'The mission told step by step, from its start to its end.'),
    ('Measure of effectiveness', 'A number that shows the users whether the mission succeeds.'), ('Four ways to verify', 'Test, analysis, inspection and demonstration.'),
    ('Parts of a good requirement', 'One thought, “shall”, a number or a named standard, a source and a way to check it.'), ('Words that cannot be checked', 'For example: easy, fast, robust, sufficient, user-friendly.'),
    ('Margin', '(A − E)/E: the allocation minus the estimate, divided by the estimate.'), ('Why margin comes early', 'Estimates usually grow as a design becomes real.'),
    ('Ground sample distance', 'GSD = Hp/f: height times pixel size, divided by focal length.'), ('Effect of a longer lens', 'Finer pixels on the ground, but a narrower picture.'),
    ('Battery with a reserve r', 'Full battery time = flight time/(1 − r).'), ('Traceability', 'Each requirement links up to its source and down to its proof.'),
    ('TBR', 'To be resolved: a value written down but not yet confirmed.'), ('U.S. weight limit for a small drone', 'It must weigh less than 55 pounds, about 25 kg.'),
    ('Mass limit of a 3U CubeSat', '6.00 kg in the CubeSat Design Specification, Rev. 14.1.'), ('Clearing an orbit in the United States', 'A satellite below 2,000 km must leave orbit within five years after its mission ends.'),
]
PLANET = [
    'Both projects answer a real need. The U.S. Geological Survey flies small drones to map beaches after storms.\x04web:{USGS}\x04 The Monitoring Trends in Burn Severity program maps large wildfires across the United States from satellite pictures.\x04web:{MTBS}\x04',
    'Student CubeSats can reach orbit through NASA’s CubeSat Launch Initiative. NASA expects its next call for proposals in 2028.\x04web:{CSLI}\x04 A finished Capstone report is good practice for such a proposal.',
]
