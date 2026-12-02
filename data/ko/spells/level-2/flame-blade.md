---
id: flame-blade
title_en: Flame Blade
title_ko: 화염 검
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Flame_Blade
source_revision: 428188
source_lastmod: '2026-11-28T13:23:16Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Bonus actions
- Bugs
- Item summoning actions
- Sources of Fire damage
- Light Emitting
uids:
- Shout_FlameBlade
properties:
  Cost: Bonus Action + Level 2 Spell Slot
  Details: 'Range: Self'
---

# 화염 검 (Flame Blade)

> 이 문서는 일반 주문을 다룬다. 메피스토펠레스 티플링의 변형은 [카니아의 유산: 화염 검](https://bg3.wiki/wiki/Legacy_of_Cania:_Flame_Blade)을, 소환되는 무기는 [화염 검 (무기)](../../equipment/weapons/flame-blade-weapon.md)를 참고하라.

**화염 검**은 [2레벨 방출술 주문](../spells.md)이다. 주문시전자는 빈손에 밝은 빛을 내는 불타는 시미터를 소환할 수 있다. 시전자는 이 검으로 근접 무기 공격을 해 적에게 화염 피해를 줄 수 있다.

## 설명

10턴 동안 손에 불타는 [시미터](../../equipment/weapons/flame-blade-weapon.md)를 소환한다. 이 검은 3d6 [화염](../../core-rules/damage-types/fire.md) 피해를 준다. 반경 3 m (10 ft)에 밝은 빛을, 반경 6 m (20 ft)에 희미한 빛을 낸다.

검은 장착을 해제했다가 다시 장착할 수 있지만, 주문시전자가 계속 지니고 있어야 한다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **세부 정보**: 사거리: 자신

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 주문 [슬롯 레벨](../spells.md)이 2레벨보다 두 단계 높아질 때마다 피해가 1d6 [화염](../../core-rules/damage-types/fire.md)씩 증가한다 (예: 레벨 4와 5에서는 총 4d6, 레벨 6에서는 5d6).

## 기술 정보

UID

`Shout_FlameBlade`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 아이템: 화염 검 (무기)

**[화염 검](../../equipment/weapons/flame-blade-weapon.md)** – 지속 시간: 10턴

피해: 3~183d6 [화염](../../core-rules/damage-types/fire.md)

**속성**

- [시미터](../../equipment/other/scimitars.md)
- [근접](../../lists/list-of-melee-weapons.md)
- [군용](../../equipment/weapons/weapons.md)
- [한손](../../equipment/weapons/weapons.md)

- 가격: 30 gp
- 무게: 0.5 kg (1 lb)

## 습득 방법

클래스:

- 클래스 레벨 3: [드루이드](../../classes/druid.md)

아이템으로 부여:

- [티플링의 악덕 영약](https://bg3.wiki/wiki/Elixir_of_Tiefling_Vice) (재충전: 1회용)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)는 [화염 검 두루마리](https://bg3.wiki/wiki/Scroll_of_Flame_Blade)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 *없다*.

## 비고

- [메피스토펠레스 티플링](https://bg3.wiki/wiki/Mephistopheles_tiefling)은 이 주문의 종족 변형을 얻지만, 그때 소환되는 무기는 일반 주문으로 소환한 무기와 다르게 작동한다. 자세한 내용은 [카니아의 유산: 화염 검](https://bg3.wiki/wiki/Legacy_of_Cania:_Flame_Blade)을 참고하라. 반면 [티플링의 악덕 영약](https://bg3.wiki/wiki/Elixir_of_Tiefling_Vice)으로 얻는 1회용 변형은 일반 주문과 똑같이 작동한다.
- 화염 검에는 연결된 [무기 행동](../../features/actions/weapon-actions.md)이 없다.
- 화염 검으로 하는 공격은 *근접 무기 명중* 굴림이 아니라 *근접 주문 명중* 굴림을 사용한다. 그 결과 일반 무기 공격에 적용되는 특성 중 다수가 화염 검 공격에는 적용되지 않고, 대신 주문과 관련된 일부 특성이 적용된다.
  - 명중 굴림은 사용자의 [주문 시전 능력치](../spells.md)를 사용한다.*[참고: 버그]* 보통은 [지혜](../../core-rules/abilities/wisdom.md)이지만, 멀티클래스인 경우 [시전자가 가장 최근에 첫 레벨을 올린 클래스의 주문 시전 능력치](https://bg3.wiki/wiki/Item_spellcasting_ability)를 사용한다.
  - 명중 굴림은 [위브의 두건](../../equipment/headwear/hood-of-the-weave.md)이나 [비전 예리함](../../conditions/arcane-acuity.md)처럼 주문 명중 굴림을 높이는 아이템과 특성의 효과를 받지만, [검술 대가의 장갑](https://bg3.wiki/wiki/Swordmaster_Gloves)처럼 무기 공격을 높이는 것의 효과는 받지 않는다.
  - 화염 검으로 하는 공격은 대부분의 특성(구체적으로는 `IsWeaponAttack()`을 검사하는 모든 것)에서 무기 공격으로 취급되지 않는다. [비전 시너지](../../conditions/arcane-synergy.md), [신비한 악당의 반지](../../equipment/rings/band-of-the-mystic-scoundrel.md), [거한 학살자](../../features/passive/colossus-slayer.md)를 비롯해 많은 것이 여기에 해당한다. 유일한 예외는 [추가 공격](../../features/passive/extra-attack.md)과 그 변형으로, 이들은 무기 공격 여부를 다른 방식으로 검사한다.
- 화염 검은 [굉음의 칼날](../level-0/booming-blade.md)에 쓸 수 있는 유효한 무기로 취급된다. 이때도 공격은 무기 공격이 아니라 주문 공격으로 간주된다.
- 대부분의 주문 공격과 마찬가지로 [피해 굴림](../../core-rules/damage.md)에 수정치가 더해지지 않는다.
- 화염 검으로 하는 공격은 대부분의 상호작용에서 주문으로 취급되지 않지만, 특별히 처리되는 상호작용이 두 가지 있다.
  - [화염신속 모자](../../equipment/headwear/pyroquickness-hat.md): 화염 검으로 명중시키면 효과가 발동해 [추가 행동](../../core-rules/resources.md)을 얻는다.
  - [전투마법사의 힘 장갑](https://bg3.wiki/wiki/Gloves_of_Battlemage's_Power): 화염 검으로 명중시키면 효과가 발동해 [비전 예리함](../../conditions/arcane-acuity.md)을 얻는다. 이 아이템은 매우 직관적이지 않고 버그가 많은 방식으로 작동하므로, 자세한 내용은 해당 문서를 참고하라.
- 화염 검은 주 무기 손과 보조 손 어느 쪽에든 장착할 수 있고 장착을 해제할 수도 있지만, 주문시전자의 소지품에 계속 있어야 한다. 따라서 던질 수도 없다.
- 주문이 끝나면 시전자는 주문을 시전하기 직전에 장착하고 있던 무기를 [행동](../../core-rules/resources.md) 소모 없이 자동으로 다시 장착한다.
  - 시전자가 주 무기 손에 [가벼움](../../equipment/weapon-properties/light-weapon-property.md) 무기를 들고 있으면(또는 [쌍수 전문가](../../features/passive/dual-wielder.md) 재주가 있고 주 무기 손에 양손 무기가 *아닌* 무기를 들고 있으면), 화염 검은 그 무기와 함께 보조 손에 장착된다. 이때 무기의 위치는 다음과 같다.
    1. 주문을 시전할 때 시전자가 *이미* 보조 손에 무기를 들고 있으면, 화염 검이 보조 손 무기를 *대체한다*. 이 상태로(화염 검이 보조 손에 있는 채로) 주문이 끝나면, 이전에 보조 손에 있던 무기는 다시 장착되지 *않고* 보조 손은 빈 채로 남는다.
    2. 반대로 주문을 시전할 때 보조 손이 *비어* 있으면, 화염 검은 *주 무기 손*에 소환되고 이전에 주 무기 손에 장착되어 있던 무기는 *보조 손*으로 옮겨진다. 이 상태로 주문이 끝나면 원래 무기는 주 무기 손으로 *되돌아가고* 보조 손은 비게 된다.
- 화염 검은 장착되어 있는 동안 사용자가 무기를 집어넣지 못하게 한다.
- 화염 검의 주문 영창 두 가지는 [실레일리](../level-0/shillelagh.md)와 같다. *Canto Te*는 라틴어로 "나는 너에게 마법을 건다"라는 뜻이고, *Para Bellum*은 라틴어로 "전쟁을 준비하라"라는 뜻이다.

## 버그

- [굉음의 칼날](../level-0/booming-blade.md)과 함께 사용하면, 명중 굴림은 굉음의 칼날의 주문 시전 능력치가 다를 경우 그쪽을 대신 사용한다.
- [단톤](../../creatures/danton.md) 같은 드루이드 [용병](../../core-rules/hirelings.md)에게 이 주문을 시전하게 한 뒤 곧바로 그 영혼을 불러들이고 다시 고용하면 영구적인 화염 검을 얻을 수 있다. 이렇게 만든 화염 검은 기술적인 `FLAME_BLADE` 상태를 잃어 일반적인 근접 무기처럼 작동한다. 그 결과:
  - 이 검의 공격은 *근접 주문 공격*이 아니라 *근접 무기 공격*으로 취급된다. 따라서 명중 굴림과 피해에 캐릭터의 일반적인 근접 무기 능력치 수정치를 사용한다. 보통은 [근력](../../core-rules/abilities/strength.md)이지만, [칼날의 계약](../../features/actions/pact-of-the-blade.md)이나 [무술: 날렵한 공격](../../features/passive/martial-arts-dextrous-attacks.md) 같은 특성으로 바뀔 수 있다.
  - 더 이상 소환자에게 결속되지 않으며, 집어넣거나 던지거나 다른 파티원에게 넘길 수 있다.
  - 더 이상 [전투마법사의 힘 장갑](https://bg3.wiki/wiki/Gloves_of_Battlemage's_Power)이나 [화염신속 모자](../../equipment/headwear/pyroquickness-hat.md)와 상호작용하지 않는다.
  - 더 이상 빛을 내지 않으며 불타는 시각 효과도 사라진다.
