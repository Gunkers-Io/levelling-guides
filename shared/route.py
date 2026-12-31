"""The levelling route: the order and level bands of RestedXP's Forever Horde Dungeon Guide (4.11.46), summed up in our own words.
Only the outline is here. The steps, quests and coordinates belong to RestedXP: https://www.restedxp.com
Row: [from, to, name, 'q' quest zone | 'd' dungeon, what to do, [where its quests start], optional?]"""
START={
'druid':[[1,6,'Mulgore','q','Tauren start. Finish the Camp Narache quests.'],[6,12,'Mulgore','q','Bloodhoof Village, then the Bear Form quest at 10.']],
'paladin':[[1,6,'Tirisfal Glades','q','Undead start. Finish Deathknell.'],[6,12,'Tirisfal Glades','q','Brill, with the paladin quests at Bandarion Keep.'],[12,14,'Silverpine Forest','q','A short stop at the Sepulcher before Kalimdor.']],
'priest':[[1,6,'Durotar','q','Troll start. Finish the Valley of Trials.'],[6,10,'Durotar','q',"Sen'jin Village and Razor Hill."],[10,12,'Durotar and Tirisfal','q','Finish Durotar, then take the zeppelin to Tirisfal.'],[12,14,'Silverpine Forest','q','A short stop at the Sepulcher before the Barrens.']]}
RUN=[
[12,16,'The Barrens','q','Quest around the Crossroads. This also starts the first dungeon quests.'],
[16,17,'Ragefire Chasm','d','First dungeon, under Orgrimmar.',['Thunder Bluff','Orgrimmar','Undercity']],
[17,18,'Ruins of Lordaeron','d','New in Forever, above the Undercity.',['Tirisfal','Undercity','Silverpine']],
[18,21,'The Barrens','q','Second Barrens pass. Most Wailing Caverns quests start here.'],
[21,22,'Wailing Caverns','d','Long run with a full quest log.',['The Barrens','Thunder Bluff']],
[22,24,'Hillsbrad','q','Tarren Mill quests.'],
[24,25,'Shadowfang Keep','d','Short run, few quests.',['Undercity','Silverpine']],
[25,26,'Southern Barrens','q','Camp Taurajo and the south.'],
[26,28,'Ashenvale','q','Also collects the Blackfathom quests.'],
[28,29,'Blackfathom Deeps','d','On the Ashenvale coast.',['Stonetalon','Ashenvale']],
[29,30,'Thousand Needles','q','A long quest stretch from Freewind Post.'],
[30,31,'Razorfen Kraul','d','At the south end of the Barrens.',['Undercity','Thunder Bluff','The Barrens']],
[31,31,'Gnomeregan','d','Reached from Booty Bay.',['Orgrimmar','Booty Bay']],
[31,32,'Hillsbrad and Arathi','q','Sets up the next two dungeons.'],
[32,33,'Excavation Site','d','New in Forever, in the Wetlands.',['Orgrimmar','Arathi','Wetlands','Thunder Bluff']],
[33,34,'City of Dalaran','d','New in Forever. You go in through the sewers, with the Dalaran Sewer Key.',['Hillsbrad','Alterac']],
[34,35,'Shimmering Flats','q','The racetrack in Thousand Needles.'],
[35,37,'Northern Stranglethorn','q','Hunting quests from the north.'],
[37,38,'Swamp of Sorrows','q','Quests from Stonard.'],
[38,38,'Dustwallow Marsh','q','A short stop at Brackenwall.'],
[38,39,'Razorfen Downs','d','Same corner as the Kraul.',['Undercity','The Barrens']],
[39,39,'Scarlet Monastery','d','Start with the Library: you need its item for the quest.',['Undercity','Thunder Bluff'],1],
[39,39,'Alterac and Arathi','q','Back to the Hillsbrad side.'],
[39,40,'Badlands','q','Quests from Kargath. Buy riding when you hit 40.'],
[40,42,'The Riverglades','q','New in Forever. A short first visit.'],
[42,42,'Stranglethorn Vale','q','Leads into the Drowned City.'],
[42,42,'The Drowned City','d','New in Forever, off Stranglethorn.',['Stranglethorn'],1],
[42,43,'Tanaris and Dustwallow','q','First Tanaris pass.'],
[43,44,'The Riverglades','q','The full visit, with the quests for the stronghold.'],
[43,44,"Krol'dok Stronghold",'d','New in Forever, in the Riverglades.',['The Riverglades'],1],
[43,44,'Uldaman','d','Quests both inside and outside the dungeon.',['Badlands','Undercity','Orgrimmar'],1],
[44,45,'Feralas','q','Quests from Camp Mojache.'],
[45,46,'Southern Stranglethorn','q','Quests from Booty Bay.'],
[46,48,'Tanaris','q',"Collects the Zul'Farrak quests."],
[48,48,"Zul'Farrak",'d','In Tanaris.',['Tanaris','Dustwallow','Thousand Needles']],
[48,49,'The Hinterlands','q','Quests from Revantusk Village.'],
[49,50,'Maraudon','d','The orange side first, then purple.',['Orgrimmar','Desolace']],
[50,50,"Feralas and Un'Goro",'q','Picks up the first Sunken Temple quests.'],
[50,51,'Stranglethorn and Blasted Lands','q','Finish the jungle, then the Blasted Lands.'],
[51,52,'Searing Gorge and Burning Steppes','q','Around Blackrock Mountain.'],
[52,53,'Azshara','q','The last planned grinding spot. A dungeon or two can replace it.'],
[53,54,'Felwood','q','First Felwood pass.'],
[54,55,"Un'Goro Crater",'q','The full crater.'],
[55,56,'Felwood and Winterspring','q','The Sunken Temple run fits in here.'],
[55,56,'Sunken Temple','d','In the Swamp of Sorrows.',['Tanaris',"Un'Goro",'Azshara'],1],
[56,57,'Blackrock Depths','d','More than one trip in, with a very full quest log.',['Badlands','Burning Steppes','Orgrimmar']],
[57,59,'The Plaguelands','q','Western, then Eastern.'],
[59,59,'Winterspring and Silithus','q','First pass.'],
[59,60,'Winterspring and Silithus','q','Second pass, to 60.']]
# class notes: [from, to, text]. {S} etc. are filled in by the page
NOTE={
'druid':[[10,11,'Do the Bear Form quest, starting in Thunder Bluff.'],[18,20,'Aquatic Form quests can start now. The route finishes them around 24 to 26.'],[20,22,'Do the Cat Form quest first. It starts in Thunder Bluff.'],[30,31,'Train Travel Form before you leave for the Kraul.'],[40,42,'Riding, dual spec and Dire Bear Form.'],[54,56,"Pick up A Better Ingredient in Un'Goro. It ends in the Sunken Temple."]],
'paladin':[[8,12,'Paladin quests at Bandarion Keep.'],[12,13,'Redemption quest. While you are in the Undercity, learn Two-Handed Swords from Archibald.'],[16,18,'Learn Two-Handed Axes in Orgrimmar while you are there for Ragefire.'],[40,42,'Free Warhorse quest, and dual spec.'],[50,56,'Pick up The Reliquary of Tyr at Bandarion Keep.']],
'priest':[[10,12,"Hex of Weakness from Ur'kyo in Orgrimmar."],[16,18,'Learn Staves on the way to Ragefire, so you can use your Spellblasting staff.'],[20,22,'Pick up Shadowguard and Devouring Plague in Orgrimmar.'],[35,37,'Shadowform, with Talented 5/5.'],[40,42,'Riding and mount.'],[50,54,'Cenarion Aid. The route does it in Azshara.']]}
# places where the route sends this class to a trainer (level band start, name)
TRAIN={
'druid':['The Barrens','Blackfathom Deeps','Thousand Needles','City of Dalaran','Shimmering Flats','Swamp of Sorrows','Razorfen Downs','The Riverglades','Stranglethorn Vale','Feralas','Southern Stranglethorn','The Hinterlands',"Feralas and Un'Goro",'Searing Gorge and Burning Steppes',"Un'Goro Crater",'Felwood and Winterspring'],
'paladin':['The Barrens','Wailing Caverns','Southern Barrens','Thousand Needles','Hillsbrad and Arathi','City of Dalaran','Shimmering Flats','Alterac and Arathi','Stranglethorn Vale','The Hinterlands',"Un'Goro Crater",'The Plaguelands'],
'priest':['Ragefire Chasm','The Barrens','Wailing Caverns','Southern Barrens','Thousand Needles','Gnomeregan','City of Dalaran','Shimmering Flats','Northern Stranglethorn','Swamp of Sorrows','Razorfen Downs','Stranglethorn Vale','Feralas',"Zul'Farrak",'The Hinterlands','Azshara',"Un'Goro Crater",'Felwood and Winterspring','The Plaguelands']}
def rows(k):
    t=set(TRAIN[k]);return [dict(a=r[0],b=r[1],n=r[2],d=int(r[3]=='d'),t=r[4],p=r[5] if len(r)>5 else [],o=int(len(r)>6),tr=int(r[2] in t)) for r in START[k]+RUN]
