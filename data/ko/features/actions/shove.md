---
id: shove
title_en: Shove
title_ko: 밀치기
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Shove
source_revision: 441197
source_lastmod: '2026-11-28T13:23:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Actions that push or pull
- Common actions
uids:
- Target_Shove
properties:
  Cost: Bonus Action
  Details:
  - 'Range: 1.5 m (5 ft)'
  - 'Pushes: Shove distance'
---

# 밀치기 (Shove)

**밀치기**는 일반 [추가 행동](../../core-rules/resources.md)으로, 사용자가 크리처나 물체를 밀쳐 멀리 밀어낼 수 있게 한다(낭떠러지 아래나 해로운 효과 속으로 밀어 넣을 수도 있다).

## 설명

대상을 밀어내려고 시도합니다. 성공 확률은 [운동](../../core-rules/skills/athletics.md)에 따라 달라지며, 숨음 또는 투명 상태이면 더 높아집니다.

밀치기 거리는 [근력](../../core-rules/abilities/strength.md)과 대상의 무게에 따라 달라집니다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md)
- **세부 정보**
  - 사거리: 1.5 m (5 ft)
  - 밀어냄: 밀치기 거리

## 기술 정보

UID

`Target_Shove`

주문 플래그

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), CombatLogSetSingleLineRoll, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## 개요

밀치기는 거의 모든 인간형이 쓸 수 있는 기본적인 일반 행동이다. [낙하 피해](../../core-rules/falling-damage.md)와 낭떠러지 때문에, 밀치기는 파티가 쓸 때나 파티를 상대로 쓰일 때나 매우 강력한 행동이 될 수 있다. 키보드와 마우스 인터페이스에서는 밀치기에 전용 단축키(V)가 있다. 다른 능력과 마찬가지로 능력 바에서도 사용할 수 있다.

밀치기를 사용하면 성공 확률(퍼센트) 미리보기와 함께, 밀어내기에 성공했을 때 물체나 캐릭터가 날아가는 궤적과 착지 위치가 표시된다. 밀치기의 성공 확률과 거리는 아래에 설명하는 여러 요인에 따라 달라진다.

밀치기가 유효하려면 대상 크리처가 평소 서 있을 수 있는 위치나 전용 낭떠러지에 떨어져야 한다. 낭떠러지는 커서를 올렸을 때 나타나는 "낭떠러지" 툴팁으로 알아볼 수 있다. 크리처를 낭떠러지로 밀면 즉사하지만, 시체와 지니고 있던 전리품은 (대개) 영영 잃게 된다.

크리처를 유효하지 않은 위치(예: 벽 속)로 밀려고 하면 밀치기 미리보기가 빨간색으로 표시된다. 게임이 플레이어 캐릭터의 유효하지 않은 밀치기를 막지는 않지만, 굴림에 성공하더라도 대상은 움직이지 않는다.

## 굴림

아군이 아닌 크리처를 밀치려 할 때는 대상과 밀치는 쪽 모두 *대결* 굴림으로 기술 판정을 한다. 밀치는 쪽은 일반적인 [운동](../../core-rules/skills/athletics.md) 판정을 하고, 그 난이도는 대상의 수동 기술 수치로 정해지는데 운동 *또는* [곡예](../../core-rules/skills/acrobatics.md) 중 높은 쪽을 쓴다.[1]*[참고: 버그]* 이 수동 기술 수치는 10 + 기술 보너스이며, 해당 기술 판정에 [이점](../../core-rules/advantage.md)이 있으면 5를 더하고 [불리점](../../core-rules/advantage.md)이 있으면 5를 뺀다. 예를 들어 근력 17에 운동 숙련이 있고 현재 [격노 중](../../conditions/rage-condition.md)인 1레벨 바바리안의 수동 운동 수치는 다음과 같다.

10 + 3 (근력 수정치) + 2 (숙련) + 5 (근력 판정 이점) = 20

밀치는 쪽의 굴림이 대상의 수동 기술 수치 이상이면 밀치기에 성공한다. 밀치기 시도는 치명적 실패가 나지 않는다. [숨기](../../conditions/hiding.md)와 [투명](../../conditions/invisible.md)은 둘 다 밀치기의 운동 판정에 [이점](../../core-rules/advantage.md)을 준다.*[참고: 버그]*

대결 기술 판정에 관한 정보는 게임 안에서 쉽게 확인할 수 없는데, 전투 기록에 밀치기 기술 판정의 난이도가 항상 0으로 잘못 표시되기 때문이다. 다만 밀치기 전에 표시되는 성공 확률 미리보기는 정확하다.

밀치기는 전투 중에 기술 판정을 하는 몇 안 되는 경우 중 하나다. 따라서 [주술](../../spells/level-1/hex.md)의 효과 중 지정한 능력치의 기술 판정에 [불리점](../../core-rules/advantage.md)을 주는 부분이 쓸모 있는 몇 안 되는 경우이기도 하다. [근력](../../core-rules/abilities/strength.md)에 주술을 걸면 적이 나를 밀치는 데 성공할 확률이 크게 줄고, 근력이 높은 적을 밀치기도 쉬워진다. [민첩](../../core-rules/abilities/dexterity.md)에 주술을 걸면 민첩이 높은 적을 밀치기가 훨씬 쉬워진다. 조사 창에서는 적의 기술 보너스를 볼 수 없다는 점에 유의한다. 따라서 그런 정보가 없을 때는 이 두 [능력치](../../core-rules/abilities.md) 중 높은 쪽에 주술을 거는 편이 좋을 수 있다.

아군을 대상으로 할 때는 밀치기에 기술 판정이 필요 없으며, 성공적인 밀치기의 다른 전제 조건을 모두 충족하면 항상 성공한다. 이 동작은 패치 6에서 추가되었으며, 그 전에는 아군을 밀칠 때도 기술 판정을 통과해야 했다.

## 최대 무게

밀치기를 시도할 수 있는지는 우선 대상 물체의 무게와 크리처의 근력 수치로 결정된다. 조건은 다음과 같다.

근력 수치×배수≥대상 물체 무게.

이것은 흔히 쓰는 근력 능력치 수정치가 *아니라* 근력 수치 전체라는 점에 유의한다. 배수는 기본 12이지만, [확대](../../conditions/enlarged.md)된 크리처는 28.2로 늘고 [축소](../../conditions/reduced.md)된 크리처는 5.1로 준다.[2]

[노움](../../races/gnome.md)처럼 작은 캐릭터도 최대 밀치기 무게에 불이익을 받지 *않는다*. 배수는 확대/축소 상태에 의해서만 조정되며 [크리처 크기](../../core-rules/creature-size.md)와는 무관하다. [거상의 영약](../../conditions/elixir-of-the-colossus-condition.md)이나 [거인 형상](../../conditions/giant-form-condition.md)처럼 기능상 동일한 효과도 최대 밀치기 무게에는 영향을 주지 않는다.

무게 조건을 충족하지 못한 채 물체나 크리처를 밀치려 하면 "밀치기에는 너무 무겁습니다."라는 메시지가 표시된다.

## 거리

물체나 크리처가 밀려나는 거리는 밀치는 쪽의 근력과 밀리는 물체의 무게에 따라 달라진다. 이 거리는 최소 1 m (3 ft), 최대 6 m (20 ft)로 제한된다.[3] 다만 최대 밀치기 거리는 평지를 기준으로 한 것이다. 물체를 낭떠러지 아래로 밀치면 떨어지는 동안에도 포물선 궤적을 이어 가므로 6 m (20 ft)보다 멀리 갈 수 있다.

## 전술

밀치기는 지형과 환경 위험 요소를 활용하기에 아주 좋은 수단이다. 적을 높은 곳에서 밀어 떨어뜨리면, 4 m (13 ft) 이상 떨어질 경우 [낙하 피해](../../core-rules/falling-damage.md) 규칙에 따라 피해를 받는다. 또한 8 m (27 ft) 이상 떨어지면 [내성 굴림](../../core-rules/saving-throws.md) 없이 [넘어짐](../../conditions/prone.md) 상태가 된다. 적을 낭떠러지로 미는 것은 더욱 강력하지만, 적이 지닌 전리품을 모두 잃게 된다.

적을 밀어 죽이는 뻔한 용도 외에도 밀치기에는 다양한 창의적 용도가 있다.

- 물러나기 전에 위협이 되는 적을 사거리 밖으로 밀어내 [기회 공격](../passive/opportunity-attack.md)을 피하는 데 쓸 수 있으며, 파티의 적도 이 전술을 쓸 수 있다.
- [수면](../../conditions/sleeping.md) 상태인 크리처를 깨우거나, [최면 문양](../../spells/level-3/hypnotic-pattern.md) 같은 일부 주문의 효과를 떨쳐 내도록 돕는 데 쓸 수 있다.
- 밀치기(또는 밀치기 시도만으로도)는 [격노](../../conditions/rage-condition.md)를 유지하는 데 필요한 공격으로 간주된다.
- 아군을 위험한 효과의 범위 밖으로 밀어낼 수 있다. 예를 들어 플레이어 캐릭터는 [미젤](../../creatures/meazel-creature.md)에게 [목 졸림](../../conditions/garrotted.md)을 당한 아군을 밀쳐 그 효과를 끊을 수 있다.

## 관련 특성

- [거인의 장화](boot-of-the-giants.md) - 밀치기와 비슷한 특수 행동으로, 대상에게 [비무장 타격](unarmed-strike.md) 피해를 추가로 준다.
- [돌격자](../passive/charger.md) - 특수 밀치기 능력인 [돌격자: 밀치기](charger-shove.md)를 부여한다. 이 능력은 [행동](../../core-rules/resources.md) 하나*와* [추가 행동](../../core-rules/resources.md)을 모두 소모하지만, 실제로 기본 밀치기보다 더 강하거나 효과적으로 밀치지는 않는다.
- [변위](../illithid-powers/displace.md) - 밀치기로 [낙하 피해](../../core-rules/falling-damage.md)를 줄 때, 이 특성이 추가 [정신](../../core-rules/damage-types/psychic.md) 피해를 더한다.
- [던지기](throw.md)와 [임기응변 근접 무기](improvised-melee-weapon.md) - 크리처를 던지거나 즉석 무기로 쓰려 할 때는 대결 운동 굴림을 하며, 숨기로 얻는 이점이 없다는 점만 빼면 밀치기와 동일하다.

## 관련 아이템

- [버팀의 고리](../../equipment/rings/bracing-band.md) - 적을 밀친 뒤 한 턴 동안 방어력 +1을 얻는다. 다른 방법으로 적을 밀어낼 때도 작동한다.
- [시체분쇄기](../../equipment/weapons/corpsegrinder.md) - 이 무기의 특수 무기 행동은 일반 밀치기 거리로 밀어내는 거리를 정한다.
- [사신의 포옹](../../equipment/armour/reapers-embrace.md), [강력한 옷](../../equipment/armour/the-mighty-cloth.md), [활보의 장화](../../equipment/footwear/boots-of-striding.md), [헬더스크 장화](../../equipment/footwear/helldusk-boots.md)는 밀치기로 강제 이동당하는 것을 막을 수 있다.

## 도전 과제

- **밀어 떨어뜨리기**: 낙하 피해로 크리처를 처치한다.

## 버그

- 밀치기의 대상이 어떤 종류든 굴림에 이점을 주는 상태를 가지고 있으면, 대상은 밀쳐질 때의 난이도를 정하는 데 곡예를 쓸 수 없고 대신 운동을 쓴다. 이 경우 밀치는 쪽은 숨음 상태일 때 이점을 얻지 못하고, 대신 밀치기의 대상이 숨음 상태일 때만 이점을 얻는다.

## 각주

1. ↑ `Scripts/thoth/helpers/CommonConditions.khn`의 `ShoveCheck()` 정의에서.
2. ↑ `Scripts/thoth/helpers/CommonConditions.khn`의 `CanShoveWeight()` 정의에서.
3. ↑ `Public/Shared/Stats/Generated/Data/Data.txt`의 `ShoveDistanceMin` 및 `ShoveDistanceMax` 정의에서.
