# Display status label per product (Jeff decision 2026-12-01: keep discontinued / non-US rows with a clear label).
# Labels restate verified facts already in products.json (us_commercial_status, approvals, markets); nothing new is inferred.
DIST='US: in commercial distribution per GUDID'
S={
 'mdt-endurant-ii':DIST,'mdt-endurant-iis':DIST,
 'mdt-endurant-ii-aui':'FDA approved (P100021); GUDID distribution not separately checked',
 'mdt-endurant-ii-limb':'FDA approved (P100021); GUDID distribution not separately checked',
 'mdt-endurant-ii-iliac-ext':'FDA approved (P100021); GUDID distribution not separately checked',
 'mdt-endurant-ii-aortic-ext':'FDA approved (P100021); GUDID distribution not separately checked',
 'mdt-valiant-captivia':DIST,
 'mdt-valiant-navion':'Recalled (Feb 2021); not in US commercial distribution per GUDID',
 'gore-excluder':DIST,'gore-cexc':DIST,'gore-ibe':DIST,'gore-ctag':DIST,'gore-tbe':DIST,'gore-tambe':DIST,
 'cook-zenith-flex':DIST,'cook-zenith-aaa-legs':DIST,'cook-zenith-spiral-z':DIST,'cook-zenith-renu':DIST,'cook-zfen':DIST,'cook-zbis':DIST,
 'cook-zenith-alpha-thoracic':DIST,
 'cook-zenith-tx2':'Not in US commercial distribution per GUDID',
 'cook-zenith-dissection':DIST,
 'cook-zenith-alpha-aaa':'Not FDA approved (no US PMA found); outside US',
 'cook-tbranch':'Not FDA approved (no US PMA found); outside US',
 'elx-afx2':DIST,'elx-vela':DIST,'elx-alto':DIST,'elx-ovation-ix':'Discontinued in the US (Oct 31, 2020, per Endologix 2025 Annual Clinical Update); GUDID still lists in distribution','elx-ovation-ix-iliac':DIST,
 'ta-treo':DIST,'ta-relaypro':DIST,
 'ta-relayplus':'US: partially in commercial distribution per GUDID (82 of 164 device IDs)',
 'ta-thoraflex':'FDA approved (P210006); open surgical device',
 'ta-anaconda-cm':'Not FDA approved; custom-made, outside US only',
 'cordis-incraft':'FDA approved (P150002); no GUDID records, US distribution unconfirmed',
 'endospan-nexus':DIST,
 'art-etegra':'Not FDA approved (no US PMA found); outside US',
 'art-eliac':'Not FDA approved (no US PMA found); outside US',
 'art-enside':'Not FDA approved (no US PMA found); outside US',
 'art-extra-design':'Not FDA approved; custom-made, outside US only',
 'art-evita-open-neo':'Not FDA approved (no US PMA found); outside US; open surgical device',
 'art-amds':'FDA approved (P250055); open surgical adjunct (uncovered stent)',
 'lombard-aorfix':'Not available for use in the USA (per Lombard Medical); FDA approved (P110032)',
}
# Guide category (picker group). Original subcategory text is shown as "Device type".
C={'AAA main body':['mdt-endurant-ii','mdt-endurant-iis','mdt-endurant-ii-aui','gore-excluder','gore-cexc','cook-zenith-flex','cook-zenith-alpha-aaa','elx-afx2','elx-alto','elx-ovation-ix','ta-treo','cordis-incraft','art-etegra','lombard-aorfix'],
 'Iliac limbs & extensions':['mdt-endurant-ii-limb','mdt-endurant-ii-iliac-ext','cook-zenith-aaa-legs','cook-zenith-spiral-z','elx-ovation-ix-iliac'],
 'Aortic cuffs':['mdt-endurant-ii-aortic-ext','cook-zenith-renu','elx-vela'],
 'Thoracic (TEVAR)':['mdt-valiant-captivia','mdt-valiant-navion','gore-ctag','cook-zenith-alpha-thoracic','cook-zenith-tx2','cook-zenith-dissection','ta-relaypro','ta-relayplus'],
 'Iliac branch':['gore-ibe','cook-zbis','art-eliac'],
 'Branched (arch & TAAA)':['gore-tbe','endospan-nexus','gore-tambe','cook-tbranch','art-enside','art-extra-design'],
 'Fenestrated':['cook-zfen','ta-anaconda-cm'],
 'Open hybrid arch & AMDS':['ta-thoraflex','art-evita-open-neo','art-amds'],
}
CAT={i:c for c,L in C.items() for i in L}
# Internal research notes reworded for public display (facts unchanged)
NOTE={
 'cook-zenith-flex':'Pass 07: indication, neck/iliac criteria, sizes, Fr, fixation and materials now come from the Cook Zenith Flex AAA IFU (T_ZAAAF_REV5), main body and iliac legs only. The original Zenith AAA SSED is not used for this model.',
 'elx-ovation-ix':'Pass 08: indication, neck diameter/angulation, iliac landing zone, length, fixation and materials come from the Ovation iX US IFU (2020), which names Ovation iX. The original Ovation FDA summary (2012) names "Ovation", not "Ovation iX"; it is not applied. Minimum neck length is not stated in the Ovation iX IFU.',
 'ta-thoraflex':'Open surgical (frozen elephant trunk) device, listed in its own category.',
 'art-evita-open-neo':'Open surgical (frozen elephant trunk) device, listed in its own category.',
 'art-amds':'Uncovered stent, not a stent graft; listed with open hybrid arch devices.',
 'cook-zenith-flex#keep':None,
}
