---
id: vampiric-touch
title_en: Vampiric Touch
title_ko: 흡혈의 손길
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Vampiric_Touch
source_revision: 379776
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Necromancy spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Melee spell attacks
- Actions
- Sources of Necrotic damage
- Bugs
- Recastable spells
- Sources of healing
uids:
- Target_VampiricTouch
properties:
  Cost: Action + Level 3 Spell Slot
  'Damage: 3~18': 3d6 Necrotic
  Details:
  - Melee Spell Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - Concentration
---

# 흡혈의 손길 (Vampiric Touch)

**흡혈의 손길**은 [3레벨 사령술 주문](../spells.md)이다. 주문시전자는 근접 거리에서 대상의 생명력을 빨아들일 수 있다.

## 설명

적에게 손을 대어 생명력을 빨아들이고, 그 절반만큼 [생명력](../../core-rules/hit-points.md)을 회복합니다.

10턴 동안 [주문 슬롯](../spells.md)을 추가로 소모하지 않고 **흡혈의 손길**을 다시 사용할 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [3레벨 주문 슬롯](../spells.md)
- **피해: 3~18**: 3d6 [사령](../../core-rules/damage-types/necrotic.md)
- **세부 정보**
  - 근접 주문 [명중 굴림](../../core-rules/attacks.md)
  - 근접: 1.5 m (5 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 이 주문을 더 높은 레벨로 시전하면 3레벨을 넘는 주문 슬롯 레벨마다 1d6 [사령](../../core-rules/damage-types/necrotic.md) 피해를 추가로 준다.

## 기술 정보

UID

`Target_VampiricTouch`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 흡혈의 손길

**[흡혈의 손길](https://bg3.wiki/wiki/Vampiric_Touch_(condition))**

지속 시간: 10턴

- 턴마다 [행동](../../core-rules/resources.md)을 사용해 [주문 슬롯](../spells.md)을 소모하지 않고 흡혈의 손길을 다시 시전할 수 있다.

## 습득 방법

클래스:

- 클래스 레벨 5: [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (늪), [죽음 권역](../../classes/subclasses/death-domain.md) (권역 주문)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

다른 습득 방법:

- [3레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [흡혈의 손길 두루마리](https://bg3.wiki/wiki/Scroll_of_Vampiric_Touch)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- [흡혈의 손길](https://bg3.wiki/wiki/Vampiric_Touch_(condition)) 상태가 활성화된 동안, 시전자는 같은 레벨의 *부여된* 흡혈의 손길 주문을 받는다. *부여된 주문*은 원래 주문을 사용한 뒤 시전자에게 주어지며, [집중](../../core-rules/concentration.md)이 깨지지 않는 한 주문 슬롯을 더 쓰지 않고 다시 시전할 수 있다. 부여된 주문은 시전자의 습득한 주문 목록(즉 게임 내 주문책 아이콘)과 직접 연결되어 있지 않다. 따라서 멀티클래스 상태에서 부여된 주문을 사용하면, 이후의 재사용에는 흡혈의 손길을 처음 시전할 때 쓴 주문 시전 수정치가 아니라 가장 최근에 얻은 주문 시전 클래스의 주문 시전 수정치가 사용된다. 이 경우 주문 내성 난이도가 예상보다 낮아질 수 있다.

## 버그

- 재시전 가능한 주문의 [4레벨 주문 슬롯](../spells.md), [5레벨 주문 슬롯](../spells.md), [6레벨 주문 슬롯](../spells.md) 버전에는 `PowerLevel` 항목이 없어, 특히 컨트롤러를 사용할 때 UI에 [3레벨 주문 슬롯](../spells.md) 버전인 것처럼 표시된다. 그러나 이 버전들은 실제로는 올바른 레벨로 시전*된다*.
