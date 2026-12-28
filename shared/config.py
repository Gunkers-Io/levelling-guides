"""Per-class settings for the twink layer. Hours come from model/quest.py and model/q2.py (28 Dec 2026)."""
HOURS={'Feral Druid':74,'Ret Paladin':76,'Shadow Priest':78};HOURS_B={'Feral Druid':69,'Ret Paladin':69,'Shadow Priest':74}
BEN='Formula from Beneris, the Barrens; any skilled enchanter can apply it.'
WHITE={'Chest':['Thin Cloth Armor','inv_chest_cloth_21','White, any class, no level needed'],'Wrist':['Thin Cloth Bracers','inv_bracer_13','White, any class, no level needed'],'Hands':['Thin Cloth Gloves','inv_gauntlets_18','White, any class, no level needed'],'Feet':['Thin Cloth Shoes','inv_boots_05','White, any class, no level needed'],'Back':['Linen Cloak','inv_misc_cape_02','White, any class, no level needed'],'Neck':['Tarnished Silver Necklace','inv_jewelry_necklace_01','The only level 1 neck. Never stack it: the enchant is lost.']}
STR={'Neck':[[1,'Necklace - Strength','+5 Strength',BEN]],'Back':[[1,'Cloak - Agility','+5 Agility',BEN]],'Chest':[[1,'Chest - Greater Stats','+4 all stats','World-drop formula.']],'Wrist':[[1,'Bracer - Superior Strength','+9 Strength','']],'Hands':[[1,'Gloves - Superior Strength','+15 Strength','Players report this one may not be out yet; Greater Strength (+10) is the fallback.']],'Feet':[[1,'Boots - Speed','+8% speed',BEN+' Minor Speed (+4%) is the cheap version.']]}
BUFFS=[['Dragonslayer','inv_misc_head_dragon_01','+10% crit, +140 attack power, up to +80 spell damage. 2 hours.','A player hands in the Head of Onyxia. Reaches every capital.','2 hours. Wait in a capital for an Onyxia head.'],
 ["Warchief's Blessing",'spell_arcane_teleportorgrimmar','+300 health, 15% haste, 10 mana every 5 sec. 1 hour.',"A player hands in Rend Blackhand's head. Capitals only since 9 December.",'1 hour, and you lose it if you die.'],
 ['Songflower','spell_holy_mindvision','+5% crit and +15 to all stats. 1 hour.','A cleansed Songflower in Felwood, for levels 50 and up.','1 hour, Felwood. For 50 and up.']]
START=['Buy <b>white</b> items only. Green and blue gear binds when you equip it, so it cannot be passed on.','Keep each white piece until the level shown, then <b>re-enchant</b> the new one.','Pick <b>Legacy</b> Talented 5/5 and Well Rested 5/5 first.']
C={
'druid':dict(cls='Druid',me='Feral Druid',selfName='Self-found · under 500g',selfNum='GEAR · ONE JOURNEY · UNDER 500 GOLD',lede='Bought from your main, not farmed. The white items work from level 1; the number on an icon is your next upgrade.',
 white={**WHITE,'Weapon':['Large Club','inv_mace_01','White two-hander, no level needed']},
 ench={**STR,'Weapon':[[1,'Fiery Weapon','40 Fire damage procs','Best or level with Crusader until the late 40s in our model, and cheaper. Fine to keep to 60.'],[50,'Crusader','+100 Strength procs','Only if gold is no object: about 1% faster than Fiery from here.']]},
 speed=[[1,'+8% with boot enchant'],[20,'+30% in Cat Form (Feral Swiftness)'],[30,'+40% Travel Form'],[40,'+60% mount, 100 gold']],
 start=START+['Set aside <b>150 gold</b> for 40: riding with the mount (100) and dual spec (50).']),
'paladin':dict(cls='Paladin',me='Ret Paladin',selfName='Crafted and quests',selfNum='GEAR · PROFESSIONS · CAMP',lede='Bought from your main, not farmed. Ret wants the slowest, hardest-hitting two-hander; the number on an icon is your next upgrade.',
 white={**WHITE,'Weapon':['Large Club','inv_mace_01','White two-hander, no level needed']},
 ench={**STR,'Feet':[[1,'Boots - Speed','+8% speed',BEN],[16,'Boots - Greater Agility','+7 Agility','Pursuit of Justice does not stack with other speed effects, so the speed enchant is wasted from here.']],'Weapon':[[1,'2H Weapon - Spellblasting','+65 spell damage','Slightly ahead in our model. Fiery Weapon is within 5% and cheaper. '+BEN]]},
 speed=[[1,'+8% with boot enchant'],[16,'+15% Pursuit of Justice'],[40,'+60% Warhorse, and Pursuit still adds 15%']],
 start=START+['No mount gold needed: the <b>Warhorse</b> at 40 is a free class quest.']),
'priest':dict(cls='Priest',me='Shadow Priest',selfName='Crafted and quests',selfNum='GEAR · TWINK KIT · TAILORING',lede='Bought from your main, not farmed. Spell damage first, and the staff enchant is worth more than any item before 35.',
 white={**{k:v for k,v in WHITE.items() if k!='Hands'},'Weapon':['Short Staff','inv_staff_08','White staff, no level needed']},
 ench={'Neck':[[1,'Necklace - Spell Power','+6 spell damage',BEN]],'Chest':[[1,'Chest - Greater Stats','+4 all stats','World-drop formula.']],'Wrist':[[1,'Bracer - Greater Spellpower','+16 spell damage',BEN]],'Feet':[[1,'Boots - Speed','+8% speed',BEN+' Minor Speed (+4%) is the cheap version.']],'Weapon':[[1,'2H Weapon - Spellblasting','+65 spell damage','About 20% faster at level 20 and 11% at 30 in our model. '+BEN]]},
 speed=[[1,'+8% with boot enchant'],[40,'+60% mount, 100 gold']],
 start=START+['Set aside <b>100 gold</b> for riding and the mount at 40. You have no speed bonus before it, so the boot enchant matters most here.'])}
SRC='Updated 28 Dec 2026. White-item kits: <a href="https://www.wowhead.com/forever/guide/diy-heirlooms-enchanting-low-level-gear-for-faster-leveling-in-wow-forever-35421">Wowhead, DIY Heirlooms</a>. World buffs: <a href="https://timesaver.gg/blog/wow-forever-world-buffs-capitals">Timesaver</a> and <a href="https://conquestcapped.com/guides/wow-forever/wow-forever-world-buffs/">ConquestCapped</a>. Item stats: the <a href="https://github.com/wowsims/forever">WoWSims Forever</a> database. Hours: our own model, not timed in game.'
for k,c in C.items():
    c.update(hours=HOURS,hoursB=HOURS_B,buffs=BUFFS,src=SRC,left=['Head','Neck','Shoulder','Back','Chest','Wrist'],right=['Weapon','Hands','Waist','Legs','Feet','Ring']+(['Wand'] if k=='priest' else []))
c=C['priest'];c['left']+=['Trinket']
