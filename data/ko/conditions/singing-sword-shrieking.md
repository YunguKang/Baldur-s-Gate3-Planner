---
id: singing-sword-shrieking
title_en: 'Singing Sword: Shrieking'
title_ko: '노래하는 검: 비명 지르는 중'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Singing_Sword:_Shrieking
source_revision: 447846
source_lastmod: '2026-11-28T13:55:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- Has stack type
- Has stack priority
- Has status properties
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- MAG_HARPERS_SINGING_SWORD_SHRIEKING_AURA
- MAG_HARPERS_SINGING_SWORD_SINGING_AURA
---

# 노래하는 검: 비명 지르는 중 (Singing Sword: Shrieking)

**노래하는 검: 비명 지르는 중**

- 사거리 6 m (20 ft) 이내의 적은 모든*[참고: 버그]* [내성 굴림](../core-rules/saving-throws.md)과 [명중 굴림](../core-rules/attacks.md)에 **1d4** 페널티를 받고 추가로 1d4 [천둥](../core-rules/damage-types/thunder.md) 피해를 받는다.

## 기술 정보

UID

`MAG_HARPERS_SINGING_SWORD_SHRIEKING_AURA`

[중첩 ID](../core-rules/conditions.md): `MAG_HARPERS_SINGING_SWORD_SINGING_AURA`

[이미 적용된 경우](../core-rules/conditions.md): 현재 효과를 대체

[중첩 우선순위](../core-rules/conditions.md): 1

[추가 속성](../core-rules/conditions.md): [BringIntoCombat](technical/status-properties-bringintocombat.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## 상태: 노래하는 검: 비명

**[노래하는 검: 비명](singing-sword-shriek.md)**

반경: 6 m (20 ft)

- 영향을 받은 개체는 모든*[[참고: 버그](singing-sword-shriek.md)]* [내성 굴림](../core-rules/saving-throws.md)과 [명중 굴림](../core-rules/attacks.md)에 **1d4** 페널티를 받는다. 피해를 받으면 추가로 1d4 [천둥](../core-rules/damage-types/thunder.md) 피해를 받는다.

## 버그

- 게임 내 툴팁은 비명이 정신 계열 [내성 굴림](../core-rules/saving-throws.md)에 페널티를 준다고 설명하지만, 실제로는 모든 내성 굴림*과* 명중 굴림에 적용된다.
- 1d4 [천둥](../core-rules/damage-types/thunder.md) 피해는 [폭풍 후예의 힘의 모자](../equipment/headwear/hat-of-storm-scions-power.md), [호전적인 하늘의 장갑](../equipment/handwear/gloves-of-belligerent-skies.md), [예언: 우레 같은 박수](prophecy-thunderous-applause.md)처럼 천둥 피해를 요구하는 아이템이나 효과를 발동시키지 않는다. 피해를 유발한 캐릭터가 해당 아이템/효과를 가지고 있든, [팔라 알루브: 비명](../features/actions/phalar-aluve-shriek.md)을 발동한 캐릭터이든 마찬가지다. 적이 받는 천둥 피해가 공격자에게서 나오는 것이 아니라 적*에게* 걸린 지속 효과에서 나오기 때문인데, 이런 아이템이나 효과를 발동하려면 피해가 공격자에게서 나와야 한다.
  - 이 효과는 *명예* 난이도에서 변경되어 의도대로 작동한다.

## 노래하는 검: 비명 지르는 중의 출처

- [팔라 알루브: 비명](../features/actions/phalar-aluve-shriek.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `MAG_HARPERS_SINGING_SWORD_SINGING_AURA`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 노래하는 검: 비명 지르는 중 | • 사거리 6 m (20 ft) 이내의 적은 모든*[참고: 버그]* [내성 굴림](../core-rules/saving-throws.md)과 [명중 굴림](../core-rules/attacks.md)에 **1d4** 페널티를 받고 추가로 1d4 [천둥](../core-rules/damage-types/thunder.md) 피해를 받는다. |
| [노래하는 검: 노래](singing-sword-singing.md) | • 사거리 6 m (20 ft) 이내의 모든 아군은 [명중 굴림](../core-rules/attacks.md)과 [내성 굴림](../core-rules/saving-throws.md)에 1d4 보너스를 받는다. |
