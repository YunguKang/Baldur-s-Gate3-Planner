---
id: cheaters-folly
title_en: Cheater's Folly
title_ko: 사기꾼의 어리석음
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Cheater's_Folly
source_revision: 446350
source_lastmod: '2026-11-28T13:56:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- Has status groups
- Has stack priority
- Has status properties
- Conditions
uids:
- SHA_TORTURETRIAL_SHAR_DEBUFF_1
- SHA_TORTURETRIAL_SHAR_DEBUFF_2
- SHA_TORTURETRIAL_SHAR_DEBUFF_3
- SHA_TORTURETRIAL_SHAR_DEBUFF_4
- SHA_TORTURETRIAL_SHAR_DEBUFF
---

# 사기꾼의 어리석음 (Cheater's Folly)

**사기꾼의 어리석음**

- 영향을 받은 개체는 자신의 것이 아닌 반영을 공격한 탓에 모든 [능력치](../core-rules/abilities.md)가 1 감소한다. 이 효과는 세 번 더 적용될 수 있다.

[저주](technical/cursed-status-group.md)

## 기술 정보

UIDs

`SHA_TORTURETRIAL_SHAR_DEBUFF_1`

`SHA_TORTURETRIAL_SHAR_DEBUFF_2`

`SHA_TORTURETRIAL_SHAR_DEBUFF_3`

`SHA_TORTURETRIAL_SHAR_DEBUFF_4`

[중첩 ID](../core-rules/conditions.md): `SHA_TORTURETRIAL_SHAR_DEBUFF`

[상태 그룹](../core-rules/status-groups.md): [SG_Cursed](https://bg3.wiki/wiki/SG_Cursed)

[중첩 우선순위](../core-rules/conditions.md): 1

[추가 속성](../core-rules/conditions.md): [BringIntoCombat](technical/status-properties-bringintocombat.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## 비고

- 최대 네 번까지 중첩된다.
- [자기 자신의 시험](https://bg3.wiki/wiki/Self-Same_Trial) 중 캐릭터가 다른 캐릭터의 반영을 공격하면 걸린다. (명중 굴림이 아닌 수단으로 다른 캐릭터의 반영에 피해를 주는 경우에는 이 상태가 적용되지 않는다.)
- [자기 자신의 시험](self-same-trial-condition.md)의 영향을 받지 않는 캐릭터나, 자신의 반영이 이미 쓰러진 캐릭터에게는 적용되지 않는다.

## 사기꾼의 어리석음의 출처

- [샤의 규칙](../features/passive/shars-rules.md)
