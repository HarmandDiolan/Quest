# quests.py

QUESTS = {
    "Personal Revenge(Repeatable Quests)[99-102]": [99, 100, 101, 102],
    "Unextinguisahble Fire(Repeatable Quests)[101-104]": [101, 102, 103, 104, 105],
    "Black Bear Beatdown(Repeatable Quests)[102-105]": [102, 103, 104, 105],
    "Playing With Fire(Repeatable Quests)[106-108]": [106, 107, 108],
    "The hunt is open(Repeatable)[109-110]": [109, 110],
    "Collecting Twister Crystals(Repeatable Quests)[110-115]": [110, 111, 112, 113, 114, 115],
    "Special Wrenches(Repeatable Quests)[116-118]": [116, 117],
    "Noisy Animals 2 (Repeatable Quests)[116-118]": [116, 117],
    "Selling Junk (Repeat)[118-121]": [118, 119, 120],
    "Continues Suspicion(Repeat)[121-124]": [121,122,123],
    "Vale Megantereon's threat(Repeat)[124-126]": [124,125,126],
    "Vale Wolf's threat(Repeat)[124-126]": [124,125,126],
    "Protecting the Camp[126-127]": [126],
    "Mushroom for Ursula[127-128]": [127],
    "Serben and his Wood[128-129]":[128],
    "Help Yuna 1[130-131]": [130-131],
    "Help Yuna 2[132-133]":[132-133],
    "The Predator Leader[132-132]": [132],
    "Help Yuna 3[134-135]":[134,135],
    "Collecting the Corrupted Souls(Repeatable)[136-137]": [136,137],
    "Healing the Creatures(Repetable)[136-137]": [136,137],
    "Bug Infestation(Repeatable)[138-139]":[138,139],
    "Rotten Leaf(Repeatable)[138-139]":[139],
    "[Legel's Siege] An Unexpected Wolf Invasion II\n[Legel's Siege] A potion of Ice"
    "\n[Legel's Siege] Returning to the Grave Base[140]": [140],
    "[Legel's Siege] Gathering Rations of War\n[Legel's Siege] They say Ribbit? No way!"
    "\n[Legel's Siege] Boreal Fjord's Secret[141]": [141],
    "[Legel's Siege] Stopping the Frenzy\n[Legel's Siege] Haunted by the Wraiths"
    "\n[Legel's Siege] The Wraiths of Kasya's Grave[142]": [142],
    "[Legel's Siege] The purge of Liacimor(Repeatable)\n[Legel's Siege] Holding Defenses strong..(Repeatable[143]": [143],
    "[Legel's Siege] If a chicken had a chainsaw(Repeatable)\n[Legel's Siege] Studying the Enemy(Repeatable)\n"
    "[Legel's Siege] Studying the Enemy II(Repeatable)[144]": [144]
}

PREQUEST = {
    "Suspicious Big Mud Man\nFire on Hands and Feet"
    "\n Unextingueshasble Fire\nUnextinguisahble Fire(Repeatable Quests)": [101, 102, 103, 104, 105],
    "Milly's Healthy Wonder Medicine 2\n Unknown causes... However\n Noisy Animals 1\n Noisy Animals 2 - Special Wrenches\n ***Noisy Animals 2 (Repeat) \n Special Wrenches (Repeata)***\n "
    "":[116,117],
    "Smart Yeti is preparing for an exam\nSomething urgent came up to Hilda\nSick Akisha\nNorth Wind dark power"
    "\nPagel's voice 1\nPagel's voice 2\nSomeone can help us.. Right?\nYeti inivading Arkroute\n"
    "A Strong Alliance\nTo prosper Bera village\nThe scariest monster\nA story of Valiere and Hilda\n"
    "A story of Valiere and Hilda 2\n A story of Valiere and Hilda 3\nSelling Junk\n***Selling Junk (Repeat)***": [118,119,120],
    "Embarrassed Basilone\nBasilone is avoiding to answer\nBasilone's Collegues\nCollecting the Collegues belongigs 1\n"
    "Collecting the Colleagues belongigs 2\n Collecting the Colleagues belongigs 3\nPresent for Jey\n"
    "Jey's Colleague\nBasilone's Lie\n***Continues Suspicion(Repeat)***": [121,122,123],
    "The Heneath Alliance power is needed.\nBasilone's decision\nVale Megantereon's threat - Vale Wolf's threat\n"
    "***Vale Megantereon's threat(Repeat)\nVale Wolf threat(Repeat)***": [124,125,126],
    "World at War\nA Survivor Tale 1\nA Survivor Tale 2\nDeparture into the unknown 1\nDeparture into the unknown 2\nDeparture into the unknown 3\n"
    "The Journey to the World Beyond 1\nThe Journey to the World Beyond 2\nThe Journey to the World Beyond 3\n"
    "No time to lose\nThe Celestial Gardens\nStarting the Fight 1\nStarting the Fight 2\nStarting the Fight 3\nStarting the Fight 4\n"
    "Starting the Fight 5\n***Collecting the Corrupted Souls (Repeatable)***\nCorrupted Abyss 1\nHealing Creatures 1\nHealing Creatures 2"
    "\nHealing Creatures 3\nHealing Creatures 4\n***Healing the Creatures (Repeatable)***": [136,137],
    "---------------------\nHealing Creatures 1-4\nCorrupted Abyss 1-2\nInvasion from the other side 1-2\nThe Realm of Aniamals 1-3\nNature Infect 1-3\n***Rotten Leaf(Repeatable)***": [139],
    "Healing Creatures 4\nInvasion from the Other Side\nThe Realm of Animals 1\nThe Realm of Animals 2\nThe Realm of Animals 3\n***Bug Infestation (Repeatable)***": [138,139],
    "The purge of Liacimor\nThe purge of Liacimor(Repeatable)\nHolding Defenses I\nHolding Defenses II"
    "\n***Holding Defenses strong..(Repeatable)***": [143],


}

def get_quest_name(quest_id):
    matched = [name for name, ids in QUESTS.items() if quest_id in ids]
    if matched:
        return "\n".join(matched)
    return "No Repeatable Quest"

def get_prequest(prequest_id):
    matched = [name for name, ids in PREQUEST.items() if prequest_id in ids]
    if matched:
        return "\n".join(matched)
    return "No Prequest"
