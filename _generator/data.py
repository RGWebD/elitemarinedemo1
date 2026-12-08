# -*- coding: utf-8 -*-
"""All facts for the Elite Marine demo. Sources live in /workspace/lead15/notes.md (never on the page)."""
NAME='Elite Marine Construction of NEFL'; SHORT='Elite Marine'; LEGAL='Elite Marine Construction of NEFL, LLC'
OWNER='William Hoover'; YEARS='25'
PHONE='(904) 903-6809'; TEL='+19049036809'; EMAIL='info@elitemarineofnefl.com'
CITY='Jacksonville Beach'; REGION='FL'; ZIP='32250'; COUNTY='Duval County'
GEO=(30.3073718,-81.4047596)  # listing pin; used only for the stylized chart, not published as an address
LOGO_COORDS=('30.3322° N','81.6557° W')
HOURS=[('Mon','8:00 AM','6:00 PM'),('Tue','8:00 AM','6:00 PM'),('Wed','8:00 AM','6:00 PM'),('Thu','8:00 AM','6:00 PM'),('Fri','8:00 AM','6:00 PM'),('Sat','8:00 AM','6:00 PM'),('Sun',None,None)]
SOCIAL=[('Google','https://maps.google.com/?cid=10350724778894997019','google'),
        ('Facebook','https://www.facebook.com/profile.php?id=100085816778567','facebook'),
        ('Yelp','https://www.yelp.com/biz/elite-marine-construction-of-nefl-jacksonville-beach','yelp'),
        ('LinkedIn','https://www.linkedin.com/company/elitedockbuilders','linkedin')]
MAPS_CID='https://maps.google.com/?cid=10350724778894997019'
STANDARD='Do it right. Build it strong. Stand behind the work.'
PILLARS=[('Local experience','William Hoover brings '+YEARS+' years of marine construction experience and local knowledge to every Northeast Florida waterfront.'),
         ('Quality materials','CCA treated lumber matched to every component, or WearDeck FRP composite that contains no wood at all.'),
         ('Straight answers','Clear communication from the first conversation through the last board, with a written proposal before work begins.')]

# ---------- services ----------
SERVICES=[
 dict(slug='custom-docks',n='01',name='Custom Docks',short='Docks',mk='g',photo='dock-bh',alt_photos=['lake-walk','lake-dock','rope-landing','dock-progress'],
  tag='Custom docks designed for your shoreline, your vessel and the way you use the water.',
  lead='A custom dock should fit your shoreline, your vessel and the way you want to enjoy the water. Elite Marine builds custom residential docks with careful attention to site conditions, practical access, durable materials and lasting craftsmanship.',
  includes=['New dock construction','Dock replacement and expansion','Removal of failing or poorly built docks','Custom dock layouts for residential waterfront use','Planning around shoreline access and vessel needs','Dock and lift coordination','Steps, landings, rope rails and gangways','Material and finish coordination'],
  uses=['Boarding and storing a boat','Launching personal watercraft','Fishing and sitting by the water','Moving equipment to the shoreline','Connecting to a boathouse or shoreline wall'],
  faqs=[('Can a custom dock be planned around my boat and shoreline?','Yes. Each dock is planned around the property, shoreline access, vessel needs and how you want to use the waterfront.'),
        ('Can a boat lift be included with a new dock?','Yes. Dock and lift improvements can be coordinated so the layout works as one complete waterfront system.'),
        ('What lumber does Elite Marine use?','CCA treated lumber or FRP composite lumber. WearDeck by Owens Corning is our primary source for FRP composite lumber. We do not use copper azole or ACQ lumber for marine construction.'),
        ('What treatment is used for wood in Northeast Florida salt water?','When treated wood is used, we specify CCA treated lumber matched to the component and its exposure. Wood exposed to Florida salt or brackish water generally requires an AWPA UC5C rating for marine use.'),
        ('Can you replace a dock that was built poorly?','Yes. We remove failing docks and rebuild them. One customer wrote that William removed a poorly built dock and documented the issues behind it before building their new one.')],
  guide='planning-a-custom-dock', reviews=['NeeCee Lee','Rmartycall Cal']),
 dict(slug='boathouses',n='02',name='Boathouses',short='Boathouses',mk='r',photo='redroof',alt_photos=['lakefront-bh','covered-lift','finished-roof','roof-framing','aerial'],
  tag='Covered boathouses that add protection, function and a finished gathering place to your waterfront.',
  lead='A custom boathouse adds protection, function and a finished gathering place to your waterfront. Elite Marine builds custom boathouses planned around the property, dock layout, vessel needs and the way each family uses the water.',
  includes=['Custom boathouse design and construction','Roof and structural planning','Timber roof framing and marine carpentry','Metal roof, fascia and finish work','Dock and lift integration','Access, utility and use planning','Upper decks and gathering space'],
  uses=['Keeping a boat covered and out of the sun','Storing boats and personal watercraft on lifts','Shade and seating at the water','Lighting the dock and walkway after dark'],
  faqs=[('Can a boathouse be coordinated with a dock and lift?','Yes. A boathouse can be planned with the dock, boat lift, vessel and access needs as one coordinated waterfront project.'),
        ('What should be considered when planning a boathouse?','The property, dock layout, vessel size, waterfront access and how the space will be used.'),
        ('Do you build the roof structure too?','Yes. Our photos show the full sequence: timber roof framing, roof structure, metal roof and fascia installation and the finished roof system.')],
  guide='planning-a-custom-dock', reviews=['NeeCee Lee']),
 dict(slug='boat-jet-ski-lifts',n='03',name='Boat & Jet Ski Lifts',short='Lifts',mk='g',photo='gangway',alt_photos=['dock-lift','under-lifts','roof-motor','gangway2'],
  tag='Boat and personal watercraft lifts for easy access and secure storage.',
  lead='The right lift helps protect your boat or personal watercraft while making every trip on the water easier. Elite Marine installs boat and jet ski lifts designed around the vessel, the dock layout and the waterfront setting, with straightforward planning from the first conversation.',
  includes=['Boat lift installation','Jet ski and personal watercraft lifts','Lift replacement and upgrades','Lift planning around the vessel and dock layout','Lifts added to an existing dock','Dock and boathouse coordination','Gangways and boarding access'],
  uses=['A new boat that needs a lift','Adding a jet ski to an existing dock','Replacing an aging lift','Planning a lift inside a new boathouse'],
  faqs=[('Do you install lifts for both boats and jet skis?','Yes. Elite Marine installs and replaces boat lifts and personal watercraft lifts for Northeast Florida waterfront properties.'),
        ('How is the right lift selected?','Lift planning considers the vessel or personal watercraft, the dock layout, access and the waterfront setting. Capacity is selected from documented vessel and equipment weight together with the lift manufacturer\u2019s specifications.'),
        ('Can a jet ski lift work with an existing dock?','A lift can be planned around an existing or proposed dock after reviewing the layout and waterfront conditions.'),
        ('Can boat and jet ski lifts be part of one project?','Yes. Both can be planned with the dock or boathouse so access, walking space and waterfront use are considered together.')],
  guide='choosing-a-boat-lift', reviews=['Camille Gregg']),
 dict(slug='seawalls-bulkheads',n='04',name='Seawalls & Bulkheads',short='Seawalls',mk='r',photo='bulkhead',alt_photos=['dock-lift'],
  tag='Durable shoreline protection built for Northeast Florida waterfront conditions.',
  lead='Strong shoreline protection begins with a solution suited to the property and local waterfront conditions. Elite Marine builds seawalls and bulkheads focused on dependable performance, clean execution and lasting protection for waterfront properties.',
  includes=['New seawalls and bulkheads','Replacement of aging shoreline structures','Residential seawall and bulkhead construction','Shoreline protection planned for the individual property','Access and staging planned for your property','Coordination with dock and walkway work','Clear communication from estimate through completion'],
  uses=['Visible leaning, movement or settlement','Washout, gaps or loss of soil behind a wall','A new dock or walkway that changes the shoreline','Replacing an aging shoreline structure'],
  faqs=[('What is the purpose of a seawall or bulkhead?','Seawalls and bulkheads help protect waterfront property by retaining the shoreline and creating a durable boundary at the water.'),
        ('What is the difference between a seawall and a bulkhead?','Both structures retain the shoreline, and the words are often used interchangeably. The right design depends on the property, water exposure, site conditions and project requirements.'),
        ('Is each shoreline project planned for the property?','Yes. The property, shoreline conditions, access and project goals all shape the recommended approach.'),
        ('Can shoreline protection be coordinated with a dock project?','Yes. Planning the shoreline, dock access and related improvements together creates a more coordinated scope and construction sequence.')],
  guide='seawall-or-bulkhead', reviews=['Federico Nalos']),
 dict(slug='decks-stairs-railings',n='05',name='Decks, Stairs & Railings',short='Decks',mk='g',photo='fb-0419',alt_photos=['fb-0400','fb-0403','fb-0405','fb-0407','fb-0408','st-framing','st-progress','st-railing','st-complete','house-deck'],
  tag='Waterfront decks, exterior stairs and railings, framed and finished across every level.',
  lead='The same marine carpentry that goes into a dock goes into the decks, exterior stairs and railings around a waterfront home. Elite Marine frames, builds and finishes decks across several levels, custom stair runs and railing systems.',
  includes=['Upper and multi-level deck framing','Exterior deck construction','Custom exterior stairs and landings','Railing installation','Decking and finish work','Deck repair and replacement'],
  uses=['A raised home that needs new exterior stairs','Decks across several levels','New railings around an upper deck','A deck or retaining wall built to last'],
  faqs=[('Do you build decks and stairs as well as docks?','Yes. Our current work includes a Fernandina Beach project with decks across several levels, custom stairs and railing installation, plus an exterior stair and landing project.'),
        ('Can I see a deck project from framing to finish?','Yes. The Fernandina Beach gallery on this page follows the work from upper deck framing to stairs, railings and finish work, and includes a jobsite walkthrough video.')],
  guide=None, reviews=['Federico Nalos']),
]
SVC={s['slug']:s for s in SERVICES}

# ---------- AWPA end-tag decoder (from their dock lumber guide) ----------
UC=[('UC3B','Above ground','Deck boards and rails that drain and stay above the water.','Pilings, ground contact, framing in the splash zone, or immersion.'),
    ('UC4A','Ground contact','General ground contact, freshwater exposure and frequently wet components when specified.','Direct saltwater or brackish water exposure.'),
    ('UC4B','Severe exposure','Severe decay conditions, critical components and saltwater splash zones.','Continuous marine immersion unless separately rated for it.'),
    ('UC4C','Extreme duty','Critical land and freshwater piling and very severe decay exposure.','Automatic substitution for a rating for marine borers in salt water.'),
    ('UC5C','Southern marine waters','Pilings, bracing and bulkhead components actually exposed to Florida salt or brackish water.','Marine specifications still depend on the component, preservative, species and project requirements.')]
WEARDECK=[('Marine Grade Decking\u00ae','The 5/4 \u00d7 6 inch deck board is designed to span 24 inches on center. Owens Corning rates it for ground contact and underwater use in fresh and salt water.'),
          ('Structural framing and posts','Framing and posts reinforced with fiberglass offer an alternative to wood and steel, in familiar lumber sizes, using standard woodworking methods.'),
          ('No coating required','The nonporous boards need no stain, paint or sealer, including on cut ends.'),
          ('Made in Ocala, Florida','Marine Grade Decking\u00ae and Structural Framing products are manufactured in Ocala, Florida.')]

# ---------- reviews (verbatim, Google) ----------
REVIEWS=[
 dict(name='NeeCee Lee',age='10 months ago',stars=5,svc='custom-docks',text='Will designed and built our dock!  He also removed a dock that had been built poorly and was instrumental in documenting the issues stemming from the sinking dock.  His creativity in design, selection of quality products and marine construction experience made for an amazing finished product. Happy to showcase our dock!'),
 dict(name='Federico Nalos',age='4 years ago',stars=5,svc='decks-stairs-railings',text='The work Will Hoover does is built to last. First deck and retainer wall lasted twenty-five years. Reliable Company and returing customer.'),
 dict(name='Rmartycall Cal',age='10 years ago',stars=5,svc='custom-docks',text='Best ever!  Saved my dock!  Worked with me so I could afford it.\nAll the work was done with quality in mind!'),
 dict(name='Camille Gregg',age='a year ago',stars=5,svc='boat-jet-ski-lifts',text='Will was extremely responsive and helpful! Thank you so much !!'),
]

# ---------- process (from their FAQ) ----------
PROCESS=[('Share the property','Send the property location, the work you have in mind, waterfront photographs and vessel details when relevant.'),
         ('Talk it through','A conversation clarifies your priorities, the site information needed and the next planning steps.'),
         ('Written proposal','You receive a written scope for the agreed work before anything is scheduled. An inquiry never books a date.'),
         ('Build it right','Planning, any required approvals, materials and construction, with straight answers the whole way.')]

# ---------- areas ----------
AREAS=[
 dict(slug='jacksonville',name='Jacksonville',county='Duval County',x=300,y=336,
  h='Docks and boathouses on Jacksonville\u2019s rivers and creeks.',
  water=['St. Johns River','Tributary creeks and coves','Intracoastal Waterway'],
  ctx=['Jacksonville is a river city. The St. Johns runs wide through the middle of it, and dozens of creeks, coves and tributaries branch off toward neighborhoods on both banks. A dock on open river frontage faces different wind, wake and depth than a dock tucked up a quiet creek.',
       'That is why every Jacksonville project starts at the property: the shoreline, the water access, the existing structures and the boats or personal watercraft the dock has to serve. From there we plan the dock, boathouse, lift and shoreline work as one waterfront system.'],
  focus=['custom-docks','boathouses','boat-jet-ski-lifts','seawalls-bulkheads'],
  faqs=[('What marine construction services are available in Jacksonville?','Elite Marine builds custom docks, seawalls, bulkheads, boathouses, boat lifts and jet ski lifts for Jacksonville waterfront properties. Every scope begins with a review of the site, shoreline, access and vessel needs.'),
        ('How much does a dock cost in Jacksonville?','There is no single reliable price. Dimensions, water depth, tide conditions, shoreline access, demolition, materials, utilities, permitting and any boathouse or lift all shape the scope. A written estimate for your property is the dependable way to price it.'),
        ('Do you work on river and creek properties?','Yes. River frontage and smaller creeks call for different layouts and materials, so each plan is built around the actual waterfront.')],
  photos=['lake-dock','dock-bh']),
 dict(slug='jacksonville-beach',name='Jacksonville Beach',county='Duval County',x=630,y=372,
  h='Marine construction for Jacksonville Beach waterfronts.',
  water=['Intracoastal Waterway','Tidal marsh','Salt air and salt water'],
  ctx=['Jacksonville Beach is home base. Waterfront homes on the Intracoastal side of the Beaches deal with salt exposure, tides, wind and boat traffic every day, and those conditions decide which materials belong in a dock and which do not.',
       'Salt exposure, tides, wind, site access and the relationship between the home and the water all affect planning. Material selections and layouts should respond to the actual property and the way you use the waterfront.'],
  focus=['custom-docks','boat-jet-ski-lifts','boathouses','seawalls-bulkheads'],
  faqs=[('What should Jacksonville Beach owners consider before building a dock or lift?','Start with shoreline conditions, tidal access, vessel size, available construction access, intended use and waterfront exposure. Those details define the dock, lift and material plan.'),
        ('Which lumber holds up in salt water?','Wood exposed to Florida salt or brackish water generally requires an AWPA UC5C rating. We use CCA treated lumber matched to each component, or WearDeck FRP composite, which contains no wood.')],
  photos=['covered-lift','gangway']),
 dict(slug='atlantic-neptune-beach',name='Atlantic Beach & Neptune Beach',county='Duval County',x=622,y=326,
  h='Docks, lifts and shoreline work for Atlantic Beach and Neptune Beach.',
  water=['Intracoastal marsh and creeks','Tidal access','Coastal exposure'],
  ctx=['Atlantic Beach and Neptune Beach sit just north of our Jacksonville Beach base. Waterfront lots on the marsh and creek side of the Beaches often need a longer walkway to reach usable water, and tidal access shapes where a lift or slip can go.',
       'A dock, boathouse, boat lift or jet ski lift can be planned as one coordinated system after the property, vessel, access and shoreline conditions are reviewed.'],
  focus=['custom-docks','boat-jet-ski-lifts','seawalls-bulkheads','boathouses'],
  faqs=[('Can Elite Marine coordinate a dock and boat lift in Atlantic Beach?','Yes. A dock, boathouse, boat lift or jet ski lift can be planned as a coordinated system after the property, vessel, access and shoreline conditions are reviewed.'),
        ('How does a Neptune Beach marine project begin?','With the property address and a description of the shoreline, water access, vessel and desired work. We then discuss whether the requested dock, shoreline, boathouse or lift project fits the site.')],
  photos=['lake-walk','rope-landing']),
 dict(slug='ponte-vedra-nocatee',name='Ponte Vedra & Nocatee',county='St. Johns County',x=618,y=452,
  h='Waterfront construction for Ponte Vedra and Nocatee homes.',
  water=['Intracoastal Waterway (Tolomato River)','Guana River and marsh','Community waterfronts'],
  ctx=['South of the county line, Ponte Vedra and Nocatee homes face the Intracoastal, the Tolomato and Guana marshes, and community waterfronts with their own requirements. Layout, finish and approvals all deserve attention before the first piling goes in.',
       'Custom waterfront improvements here are planned around the shoreline, dock access, vessel needs and your goals, and coordinated with the waterfront property, community setting and intended use.'],
  focus=['custom-docks','boathouses','boat-jet-ski-lifts','seawalls-bulkheads'],
  faqs=[('What can Elite Marine build for a Ponte Vedra waterfront property?','Custom docks, seawalls, bulkheads, boathouses, boat lifts and jet ski lifts. The layout and scope are planned around the property, vessel, shoreline and intended use.'),
        ('What information helps plan a Nocatee waterfront project?','The property location, photographs of the existing waterfront, the vessel or personal watercraft, the desired use and any community or property requirements. A site review then guides the scope.')],
  photos=['redroof','aerial']),
 dict(slug='st-augustine-st-johns-county',name='St. Augustine & St. Johns County',county='St. Johns County',x=712,y=680,
  h='Docks, boathouses and seawalls from Ponte Vedra to St. Augustine.',
  water=['Matanzas River','San Sebastian River','Tolomato River and marsh'],
  ctx=['St. Johns County runs from Ponte Vedra down through St. Augustine and St. Augustine Beach, with the Tolomato, Matanzas and San Sebastian rivers winding through miles of marsh. Waterfront access, shoreline protection and Florida conditions shape every project here.',
       'Contact William with the property address to discuss the exact location and the work you have in mind.'],
  focus=['seawalls-bulkheads','custom-docks','boathouses','boat-jet-ski-lifts'],
  faqs=[('Does Elite Marine serve waterfront properties throughout St. Johns County?','Yes. We serve St. Johns County, including the Ponte Vedra, Nocatee and St. Augustine areas. Contact William with the property address to discuss the exact location and requested work.'),
        ('What marine construction do you provide in St. Augustine?','Custom docks, seawalls, bulkheads, boathouses, boat lifts and jet ski lifts for waterfront properties in the St. Augustine area, each planned around its site and use.')],
  photos=['lakefront-bh','covered-build']),
]
AREA={a['slug']:a for a in AREAS}

# ---------- guides (their knowledge center, in their words) ----------
GUIDES=[
 dict(slug='dock-cost-jacksonville',title='How Much Does It Cost to Build a Dock in Jacksonville, Florida?',short='What a dock costs in Jacksonville',kick='Dock cost',photo='dock-progress',
  sub='Every custom dock has a different scope. Shoreline conditions, water depth, access, layout, materials, permits and lift equipment all affect the price.',
  q='How much does a custom dock cost in Jacksonville?',
  a='There is no single reliable price for a custom dock. Dimensions, water depth, construction access, materials, permitting needs and lift or boathouse features all affect the scope. Provide waterfront photos, the property address and vessel details, then compare written proposals with the same inclusions.',
  secs=[('What determines the price of a dock?',['The starting point is the waterfront itself. Dock length and width, water depth, tide conditions, shoreline access, elevation changes and the condition of any existing structure all influence what must be planned and built.','The intended use matters just as much. A straightforward access dock is a different project from a larger entertaining space, covered boathouse, coordinated boat lift, jet ski lift, utilities, lighting, or custom stairs and railings.']),
        ('Material quality can determine how the project performs',['Material selection is not a cosmetic line item. Decking, framing, pilings, fasteners, railings, roof components and lift equipment must be appropriate for the project requirements and constant waterfront exposure. Products that look similar at installation can differ in durability, maintenance needs, corrosion resistance, manufacturer requirements and warranty coverage.','Ask every contractor to identify the proposed products and specifications in writing. A price comparison is meaningful only when each proposal covers the same scope and material standard. An unusually low price may reflect different products, omitted components, or allowances that change later.','The lowest initial price can become the most expensive choice when unsuitable materials require premature maintenance, replacement or correction. Elite Marine emphasizes a complete, clearly documented material package selected for the waterfront project and its conditions.']),
        ('Permitting and site review come before a dependable estimate',['Requirements vary by property and project. The location, proposed dimensions, existing waterfront conditions and applicable agency or community requirements may affect the planning process. A contractor should review the specific site and identify when engineering, surveys, permits or other professional input may be needed.','Photographs and an initial conversation can help define the project, but a dependable proposal requires enough property and design information to describe the work clearly. Avoid treating a generic online price as a final budget for a specific Jacksonville waterfront.']),
        ('How to get a useful dock estimate',['Begin with the property address, current waterfront photographs, the way the dock will be used, and information about every boat or personal watercraft the project must accommodate. Note any desired boathouse, lift, seating, fishing, railing, stair, lighting or utility features.'])],
  check=['Property address and current waterfront photographs','Desired dock length, width and everyday use','Boat and personal watercraft details','Boat lift, jet ski lift or boathouse needs','Preferred decking, railings, stairs, lighting and utilities','Existing structures, shoreline work and construction access','Questions about permitting, engineering and schedule'],
  faqs=[('Can I get an accurate dock price without a site review?','A preliminary conversation may identify the likely scope, but a dependable proposal requires details about the property. Shoreline conditions, access, dimensions, materials, permitting needs and lift equipment can materially change the project.'),
        ('Does adding a boat lift change the dock cost?','Yes. The vessel, lift capacity, installation configuration, electrical requirements, dock layout and boarding access all affect the coordinated scope.'),
        ('Are permits included in every dock estimate?','Inclusions vary by contractor and project. Ask the contractor to state clearly which permitting, engineering, survey, application and agency requirements are included or excluded.'),
        ('What should I provide when requesting an estimate?','The property address, waterfront photos, intended use, preferred features, vessel details, and information about any existing dock, shoreline structure or access limitations.')],
  svcs=['custom-docks','boathouses']),
 dict(slug='planning-a-custom-dock',title='Planning a Custom Dock for Your Waterfront Property',short='Planning a custom dock',kick='Dock planning',photo='lake-walk',
  sub='A successful dock begins with your property and the way you want to use the water.',
  q='What should I plan before building a dock?',
  a='Start with how you will use the dock, your shoreline conditions and your current or future vessel. Plan walking and boarding space, lifts, a boathouse and utilities together. Gather property photos and vessel dimensions before discussing the layout and requirements for the property.',
  secs=[('Start with everyday use',['Think through the activities the dock needs to support. Boarding a boat, launching personal watercraft, fishing, sitting by the water and moving equipment all affect the layout. A clear list of priorities keeps the finished dock useful instead of simply large.','Access from the home matters too. The route to the shoreline, changes in elevation, existing structures and the space available for construction should be considered early.']),
        ('Plan around the vessel',['Boat length, beam, weight, clearance and boarding points influence slip dimensions and lift planning. If a different vessel may be purchased later, discuss that possibility before the dock and lift are finalized.','The goal is a coordinated system: the dock, boathouse, lift, utilities and walking surfaces should work together rather than being treated as separate additions.']),
        ('Match the structure to the property',['Shoreline conditions, water access, exposure and the existing waterfront all affect the project. Materials and details should be selected for durability, maintenance expectations, appearance and how the family will use the space.','Permitting and site requirements vary. A review of the project is the right place to identify the information, approvals and professional input needed before construction begins.'])],
  check=['How the dock will be used','Current and possible future vessels','Boat or jet ski lift needs','Walking, seating and boarding space','Connection to a boathouse or shoreline structure','Desired materials and maintenance expectations'],
  faqs=[('Should the boat lift and dock be planned together?','Yes. Coordinating the dock layout, vessel access, lift position and boarding space early usually creates a more practical waterfront system.'),
        ('What information helps begin a dock estimate?','The property address, photographs of the waterfront, the intended use, vessel information and a description of the improvements you have in mind.')],
  svcs=['custom-docks','boat-jet-ski-lifts']),
 dict(slug='seawall-or-bulkhead',title='Seawall or Bulkhead: Planning Shoreline Protection',short='Seawall or bulkhead?',kick='Shoreline protection',photo='bulkhead',
  sub='Shoreline protection should respond to the property\u2019s actual conditions, access and future waterfront goals.',
  q='Should my property have a seawall or a bulkhead?',
  a='The terms are often used interchangeably, so the name alone does not determine the right solution. Shoreline conditions, drainage, existing structures, construction access and the purpose of the wall should guide a review of the property and any required professional input.',
  secs=[('Understand the purpose',['The terms seawall and bulkhead are often used interchangeably in everyday conversation. Both generally describe a retaining structure at the water\u2019s edge, but the appropriate construction approach depends on the site and the loads the structure must address.','The first question is not which label to use. It is what the property needs the structure to accomplish and how it will connect with the rest of the waterfront.']),
        ('Look at the complete shoreline',['A useful site discussion considers the visible shoreline, existing wall or bulkhead, changes in grade, drainage, nearby docks, construction access and the owner\u2019s future plans. A new dock, walkway or landscaping project may influence how the shoreline work is sequenced.','Visible leaning, movement, washout, settlement, gaps or loss of soil can be reasons to seek a qualified evaluation. These signs do not establish the cause or the required repair on their own.']),
        ('Plan before selecting a solution',['Every property is different. Photographs and a conversation can help define the concern, but recommendations should be based on a review of the property and any required engineering, permitting or other professional input.','Clear planning at the beginning helps you understand the intended scope, access needs, related improvements and the steps required before construction.'])],
  check=['Current shoreline condition','Visible movement, washout or settlement','Drainage and grade near the wall','Access for construction','Nearby dock or landscape improvements','Required professional and permitting review'],
  faqs=[('Is a seawall the same as a bulkhead?','The words are often used interchangeably, but terminology and design can vary. The right approach depends on the waterfront conditions and the purpose of the structure.'),
        ('Can shoreline protection be coordinated with a dock project?','Yes. Planning the shoreline, dock access and related improvements together creates a more coordinated scope and construction sequence.')],
  svcs=['seawalls-bulkheads','custom-docks']),
 dict(slug='choosing-a-boat-lift',title='What to Consider When Choosing a Boat or Jet Ski Lift',short='Choosing a boat or jet ski lift',kick='Lift planning',photo='dock-lift',
  sub='The right lift starts with accurate vessel information and a clear understanding of the dock and waterfront layout.',
  q='How do I choose a boat or jet ski lift?',
  a='Use documented vessel dimensions and the complete supported weight, including equipment, together with the lift manufacturer\u2019s specifications. Check the dock layout, boarding access, clearance and planned installation configuration. Discuss future vessel changes before selecting the lift.',
  secs=[('Document the vessel',['Collect the boat or personal watercraft make, model, year, overall length, beam and manufacturer weight information. Include engines, fuel, batteries, gear, towers and other installed equipment when determining the complete supported load.','Use identifiable manufacturer specifications and the planned configuration to establish lift capacity and compatibility.']),
        ('Consider access and operation',['A lift should support comfortable boarding, launching, retrieval and maintenance. Dock height, walking space, controls, vessel clearance and the direction of approach all affect everyday use.','For a new waterfront project, coordinating the lift with the dock or boathouse can improve access and avoid layout conflicts. Existing docks should be reviewed to determine how a proposed lift fits the available structure and space.']),
        ('Plan for future use',['Tell the contractor if you expect to change vessels, add a jet ski or build a boathouse later. Future plans can influence lift position, dock layout, utilities and the overall project scope.','Routine inspection and maintenance remain important after installation. Follow the equipment manufacturer\u2019s instructions and use qualified professionals for electrical, structural and safety concerns.'])],
  check=['Vessel make, model and year','Overall length and beam','Documented operating weight and equipment','Existing dock or planned dock layout','Boarding and control access','Possible future vessel changes'],
  faqs=[('How is boat lift capacity selected?','Capacity should be selected using documented vessel and equipment weight together with the lift manufacturer\u2019s specifications and the planned installation configuration.'),
        ('Can boat and jet ski lifts be part of one project?','Yes. Both can be planned with the dock or boathouse so access, walking space and waterfront use are considered together.')],
  svcs=['boat-jet-ski-lifts','custom-docks']),
]
GUIDE={g['slug']:g for g in GUIDES}

# ---------- general FAQ (their FAQ page) ----------
FAQ=[('What does Elite Marine Construction of NEFL build?','Custom docks, seawalls, bulkheads, boathouses, boat lifts and jet ski lifts for waterfront properties, plus the decks, exterior stairs and railings around them.'),
 ('Who owns Elite Marine Construction of NEFL?','William Hoover owns Elite Marine Construction of NEFL and brings '+YEARS+' years of marine construction experience to the company\u2019s waterfront projects.'),
 ('What areas does Elite Marine serve?','Jacksonville, Jacksonville Beach, Atlantic Beach, Neptune Beach, Ponte Vedra Beach, Nocatee, St. Augustine, St. Johns County and surrounding Northeast Florida communities. Contact William to discuss projects elsewhere in Florida.'),
 ('How long will my waterfront project take?','There are separate stages for planning, any required approvals, ordering materials and construction. Property conditions, design decisions, access, material availability and weather affect the schedule. Ask for a proposed start window and construction duration for the agreed scope; an inquiry does not reserve a date.'),
 ('What should I compare before choosing a marine contractor?','Ask for relevant completed projects and a written scope that identifies materials, dimensions, demolition, access, utilities, cleanup, exclusions and any required professional or approval costs. Confirm the proposed schedule, payment stages, change process and warranty terms. Compare equivalent scopes before comparing totals.'),
 ('What happens after I contact Elite Marine?','Start with your property location, the work you have in mind, waterfront photographs and vessel details when relevant. The next conversation clarifies your priorities, the site information needed and the steps toward a written proposal. An email request is an inquiry, not a confirmed site visit or construction booking.'),
 ('How do I start planning a custom dock?','Begin with the property, shoreline conditions, water access, intended use, and the boats or personal watercraft the dock must serve. A review of the property helps define the appropriate layout and scope.'),
 ('Can a dock, boathouse and boat lift be planned together?','Yes. Coordinating the dock, boathouse, lift, vessel and access needs as one waterfront system produces a more functional layout.'),
 ('What is the difference between a seawall and a bulkhead?','Both structures retain the shoreline. The terminology and appropriate design depend on the property, water exposure, site conditions and project requirements.'),
 ('Does Elite Marine install jet ski lifts?','Yes. Elite Marine installs personal watercraft and jet ski lifts, including lifts planned with a new dock or evaluated for an existing dock layout.'),
 ('Why do marine construction materials matter?','Waterfront exposure places unusual demands on decking, framing, pilings, fasteners, railings, roof components and lift equipment. Material selections affect durability, appearance, maintenance and lasting value.'),
 ('What lumber does Elite Marine use?','CCA treated lumber matched to the component and its exposure, or FRP composite lumber, with WearDeck by Owens Corning as our primary composite source. We do not use copper azole or ACQ lumber for marine construction.'),
 ('How much does a dock cost in Jacksonville?','Dock cost depends on dimensions, water depth, tide conditions, shoreline access, demolition, materials, utilities, permitting, and whether the project includes a boathouse or lift. A written estimate for the property is the dependable way to price the work.'),
 ('What are your hours?','Monday through Saturday, 8 AM to 6 PM. Closed Sunday.'),
 ('How do I request an estimate?','Call William Hoover at (904) 903-6809 or email info@elitemarineofnefl.com with the property address and the type of work. You can also use the waterfront planner on our contact page to build the email for you.'),
]

# gallery groups
CATS=[('all','All'),('docks','Docks'),('boathouse','Boathouses'),('lifts','Lifts & gangways'),('shoreline','Shoreline'),('decks','Decks & stairs'),('inprogress','In progress')]
WAYPOINTS=[('hero-dusk',' 18'),('redroof','042'),('covered-lift','096'),('lakefront-bh','135'),('gangway','204'),('dock-bh','251'),('lake-dock','317')]
