---
id: sacred-flame-condition
title_en: Sacred Flame (condition)
title_ko: 신성한 불길 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Sacred_Flame_(condition)
source_revision: 447764
source_lastmod: '2026-11-28T13:57:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Conditions without sources
- Has status groups
- Conditions with shared stack IDs
- Conditions
uids:
- WYR_COURAGEBRIGHT
- BRANDING_SMITE
---

# 신성한 불길 (상태) (Sacred Flame (condition))

> [신성한 불길](../spells/level-0/sacred-flame.md)과 혼동하지 말 것

**신성한 불길**

- 영향받은 개체는 반경 1.5m에 빛을 발한다. [투명](invisible.md) 상태가 될 수 없다. 시험 동안 적들이 이 캐릭터를 대상으로 삼을 가능성이 높아진다.

## 기술 정보

UID

`WYR_COURAGEBRIGHT`

[중첩 ID](../core-rules/conditions.md): `BRANDING_SMITE`

[상태 그룹](../core-rules/status-groups.md): [SG_Light](technical/sg-light.md)

## 비고

- 이 상태는 [웜의 길](../locations/the-wyrmway.md)에서 용기의 시험을 치르는 동안, [묘지빛 푸른 횃불](../equipment/weapons/cemetery-blue-torch.md)을 집은 뒤에만 부여된다
- 이 상태는 4턴 동안 지속되며, 전투가 끝나거나 영향받은 캐릭터가 [쓰러짐](downed.md) 또는 [사망](dead.md) 상태가 되면 일찍 끝난다.

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `BRANDING_SMITE`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [낙인의 강타](branding-smite-condition.md) | • [투명](../core-rules/conditions.md) 상태가 될 수 없다. |
| 신성한 불길 | • 영향받은 개체는 반경 1.5m에 빛을 발한다. [투명](invisible.md) 상태가 될 수 없다. 시험 동안 적들이 이 캐릭터를 대상으로 삼을 가능성이 높아진다. |
