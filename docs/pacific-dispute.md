# Pacific Coast Dispute

## Campaign paths

From 1850, independent Chile can open talks over either state that its neighbor controls. Antofagasta is eligible under independent Bolivia, Peru, or the Peru–Bolivian Confederation. Tarapacá is eligible under independent Peru or the Confederation. The owner must hold the whole state uncontested and be at peace. Chile and the owner need to be free of a truce. Existing borders determine which buttons are available.

Chile sends a note to the selected owner. The response event has distinct text for Bolivia, Peru, and the Confederation. Arbitration gives +15 relations and leaves the boundary in place. Refusal gives −20 relations and gives Chile a choice between closing the dispute and opening a normal Conquer State diplomatic play. Native diplomacy handles infamy, other participants, demands, and enforcement. The journal runs one dispute per campaign. If both territories are contested, choosing the first claim is a player decision. Other relevant demands may be added through the normal play if its rules permit them.

The test campaign already had Chile in Antofagasta and independent Peru in Tarapacá after the 1837 conflict. The Tarapacá path remains available in that scenario. A surviving Confederation gets its own response and can be the target if it owns the relevant coastline. The date gate is a gameplay choice that separates the dispute from the early Confederation conflict.

Historically the Atacama border and export levy dispute began between Chile and Bolivia. Peru entered as Bolivia's ally. The early Tarapacá route and the Confederation route are alternate-history paths. [Origins of the dispute](https://www.memoriachilena.gob.cl/602/w3-article-96541.html) · [Settlement of the War of the Pacific](https://www.bibliotecanacionaldigital.gob.cl/pywb/all/20190914141534p_/http%3A/www.memoriachilena.gob.cl/602/w3-article-96351.html)

## Code and checks

- The journal and scripted buttons choose the disputed state without changing ownership or cores.
- The country events show localized options with consequences. The new scripts use base-game media aliases.
- The diplomatic-play callbacks mark and close the specific play created by this dispute. The result reads actual uncontested ownership of the selected state.
- Verify the availability buttons in three contexts: Bolivian Antofagasta, independent Peruvian Tarapacá with Chile already in Antofagasta, and a Confederation holding the coast.
- Verify arbitration, rejection followed by de-escalation, and rejection followed by a native diplomatic play. Check both back-down directions, white peace, and a territorial settlement. Reopen the save to check the same dispute cannot launch again.
- Check English and Spanish in the desktop UI. Inspect placement, images, text wrapping, readable effects, and the difference between acknowledgment and decision buttons.

## Windowless verification on 1.15.2

- The 1836 opening ran with the date gate in place and the journal remained dormant.
- A previously saved August 1861 campaign acquired the journal on a monthly tick. Chile held Antofagasta and Peru held Tarapacá. The arbitration branch completed and Peru retained Tarapacá.
- In an eligible escalation test, the engine opened and marked a native Conquer State play with Chile as initiator, Peru as target, and Tarapacá as the selected state. After saving and resuming, the play ran to a settlement. The September 1862 save shows Chile owns Tarapacá and the journal recorded its cession outcome once.
- Rejection followed by a blocked military demand closed the dispute without a transfer.
- The owner fixture confirmed the Antofagasta button's eligibility for Bolivia and for the Confederation, and the Tarapacá button's eligibility for the Confederation.
- These scenario runs used temporary choice weights. The eligible escalation scenario lowered relations further so the game would allow the war path. The production AI weights and relation effects remain in the mod source.
- The validation script passed over 3,691 provinces and verified the popup media, option labels, and consequence text. Tiger v1.19.0 reports the installed patch's established journal and state-ownership syntax as unknown. The engine loaded and ran that syntax.
- A white peace or reversed territorial outcome and the actual artwork and tooltips in both languages still require playtesting.

The War of the Triple Alliance and state remerges are outside this release. The existing Paraguay content provides the base for a later Río de la Plata crisis.
