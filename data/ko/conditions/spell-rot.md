---
id: spell-rot
title_en: Spell Rot
title_ko: 주문 부패
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Spell_Rot
source_revision: 449335
source_lastmod: '2026-11-28T13:54:59Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Has stack type
- Conditions
uids:
- LOW_ANCIENTLAIR_CURSE
- LOW_ANCIENTLAIR_CURSE_HARDCORE
- LOW_ANCIENTLAIR_CURSE
---

# 주문 부패 (Spell Rot)

**주문 부패**

- [언데드](../races/undead.md)가 아니라면 주문을 시전할 때마다 주문 레벨당 2d6 [사령](../core-rules/damage-types/necrotic.md) ([전술가](../core-rules/difficulty.md) 이상에서는 3d6 [사령](../core-rules/damage-types/necrotic.md)) 피해를 받는다.

[저주](technical/cursed-status-group.md)

## 기술 정보

UIDs

`LOW_ANCIENTLAIR_CURSE`

`LOW_ANCIENTLAIR_CURSE_HARDCORE`

전술가 버전

[중첩 ID](../core-rules/conditions.md): `LOW_ANCIENTLAIR_CURSE`

[상태 그룹](../core-rules/status-groups.md): [SG_Cursed](https://bg3.wiki/wiki/SG_Cursed)

[이미 적용된 경우](../core-rules/conditions.md): 현재 효과를 대체

## 상태: 주문 부패 괴사

**[주문 부패 괴사](spell-rot-necrosis.md)**

지속 시간: 1턴

- 주문 부패 상태에서 주문을 시전해 레벨당 2d6 [사령](../core-rules/damage-types/necrotic.md) ([전술가](../core-rules/difficulty.md) 이상에서는 2d6 [사령](../core-rules/damage-types/necrotic.md)) 피해를 받았다.

## 주문 부패의 출처

- [고대의 은신처](../locations/ancient-lair.md)에 있는 동안 캐릭터에게 적용된다.

## 비고

- 통로를 통해 [고대의 은신처](../locations/ancient-lair.md)를 나가면 자동으로 제거된다. 은신처를 나가기 전에 다른 지역으로 빠른 이동을 하면 이 상태가 제거되지 않는다.
- [저주 해제](../spells/level-3/remove-curse.md)로 이 상태를 제거할 수 있다 – 자신에게 시전하면 시전자는 시전할 때 (마지막으로) 피해를 받는다
- [아스타리온](../creatures/astarion.md)과 ([칼리드의 선물](../equipment/amulets/khalids-gift.md)을 착용한 경우) [자헤이라](../creatures/jaheira.md)는 이 상태에 면역이다 – 아스타리온은 대부분의 효과에서 언데드로 취급되지 않지만, 이 경우는 예외로 보인다.
- 소마법과 클래스 자원을 사용하는 주문([새벽의 광휘](../features/actions/radiance-of-the-dawn.md) 등)은 본래 레벨이 없으므로 피해를 발동시키지 않는다.
- [방패](../spells/level-1/shield-spell.md)는 피해를 발동시키지 않는다.
- 플레이어의 예상과 달리 피해를 발동시키는 능력은 다음과 같다:
  - [별의 회합](../classes/subclasses/circle-of-the-stars.md) [드루이드](../classes/druid.md)의 [빛나는 화살](../spells/level-1/luminous-arrow.md). 1 레벨 주문으로 취급된다
  - [신성한 강타](../features/actions/divine-smite.md). 해당 공격이 빗나가도 피해가 발동된다
  - [비전 축전지](../features/passive/arcane-battery.md) 같은 특성 덕분에 무료로 시전한 주문
