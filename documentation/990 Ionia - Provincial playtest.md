# Four provincial campaigns in 990

12 December 2026 · Local implementation and static verification

| Start | Local | Shared | Preview | First test |
|---|---:|---:|---|---|
| [Bahrl](../common/national_focus/BHL_province_focus.txt) | 40 | 32 | [72 focuses](<Bahrl Focus Tree.html>) | Ask for a Wuju teacher. Decline the invitation and follow the memorial route. Check the shelter register stays local. |
| [Shon-Xan](../common/national_focus/SXN_provincial_990.txt) | 48 | 32 | [80 focuses](<Shon-Xan Focus Tree.html>) | Take the village charter and ask Darha for a statement. Refuse it as Navori and check the moot continues without her. |
| [Houhjo](../common/national_focus/HJO_provincial_990.txt) | 44 | 32 | [76 focuses](<Houhjo Focus Tree.html>) | Request a hearing at Pallas. Check the host receives its benefit only once across both the Spirit Road and island events. |
| [Zhyun](../common/national_focus/ZHY_provincial_990.txt) | 51 | 32 | [83 focuses](<Zhyun Focus Tree.html>) | Follow the public inquiry without a sponsor. Test a refused offer and the 45-day retry when a matching mandate exists. |
| [Navori](../common/national_focus/ION_provincial_990.txt) | 66 | 32 | [98 focuses](<Navori Focus Tree.html>) | Check that only Navori has Publish the Assembly's Accounts. Its local projects still unlock it. |

Use the fresh 990 start with Runeterra, Quarior, Azir and Runeterra Radio in that order. The shared definitions are in sections 03 and 10 of Navori's script. Run `python -B tools/build_navori_tree.py` to check and refresh all five previews. Select Congress to jump to the regional opening. The previews show prerequisite lines. The script panel includes extra availability conditions.

## Shared progression

1. Complete the local opening while independent and holding the original seat. Correspond with the Provinces opens the decisions panel. The separate Common Charter requires compatible partners in a provincial faction.
2. Refuse all offers. Complete Read the Empty Chairs and one domestic line such as When the Blossoms Return. Reach the Congress and choose Our Own Seal without joining a faction.
3. Exchange clerks, agree on weights and separately refuse observer access. Check the trade spirit appears on both sides only once. Withdraw a single agreement. Check the other rights survive. Save and reload with an open offer and test a seat loss across the weekly review.
4. With matching charters, use Provincial Diplomacy and finish Joint Field Exercises. A League of Provinces and those exercises lead to federal and merger business. Reconsideration costs 15 political power after 90 days. An independent signatory retains its government in the federal council. A merger still uses the separate Champion Accords decision. Leaving the request unanswered defaults to refusal.
5. In multiplayer, check one transfer of 20 support items on evacuation and one warning per observer during a continuous defensive war. Confirm refusal and withdrawal from both sides.

## Verification boundary

Local scripts add 150 provincial focuses and 28 common focuses. Four existing cooperation focuses are shared. The four provinces have 18 political endings between them. The 48 additional national spirit definitions include successive stages and mutually exclusive outcomes. Art uses existing registered sprites. Darha answers by correspondence. Zhyun begins without a predetermined finding about Jhin's custody.

The five source previews passed count, position, dependency, exclusion and shared-descendant checks. The repository validator produced the same 261 diagnostics as the saved baseline. The running game predates these edits. Native layout, event timeouts, AI choices, save migration and multiplayer remain unverified. The larger Navori and Noxian Ionia proposals in [Six campaigns](<990 Ionia - Six campaigns.md>) remain separate work.
