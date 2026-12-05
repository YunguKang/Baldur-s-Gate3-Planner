---
id: weapon-actions
title_en: Weapon actions
title_ko: 무기 행동
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Weapon_actions
source_revision: 409573
source_lastmod: '2026-11-26T21:30:44Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions
---

# 무기 행동 (Weapon actions)

**무기 행동**은 캐릭터가 들고 있는 무기 종류에 따라 부여되는 [행동](../../core-rules/resources.md)이다. 보통 이 행동은 일반 공격보다 어떤 면에서 더 나은 특수 공격이다. 무기 종류마다 고유한 무기 행동 구성이 있어 무기 분류를 구별하는 데 도움이 된다. 예를 들어 [장검](../../equipment/other/longswords.md)은 [찢기](lacerate.md), [돌진 공격](rush-attack.md), [칼자루 타격](pommel-strike.md) 행동을 부여한다. 또한 많은 특수 무기에는 무기 종류가 부여하는 행동 외에 고유한 무기 행동이 있다.

무기의 *무기 행동*을 사용하려면 사용자가 해당 무기 종류에 [숙련](../../core-rules/proficiency.md)되어 있어야 하고, 그 무기를 주 무기 손이나 양손에 장착하고 있어야 한다. 보조 손 무기는 무기 행동을 부여하지 않는다.

따로 명시되지 않는 한, 각 무기 행동은 [짧은 휴식](../../core-rules/resting.md)마다 한 번 사용할 수 있다. 이 제한은 무기가 아니라 캐릭터에 적용된다. 따라서 소모한 무기 행동은 새 무기를 장착해도 회복되지 않지만, 같은 무기 종류의 같은 무기 행동을 다른 캐릭터들이 짧은 휴식 없이 사용할 수는 있다. 무기 행동은 공격이 빗나가도 소모된다.

## 무기 행동 난이도

많은 무기 행동은 대상에게 약화 상태를 유발할 수 있는 공격이다. 이런 공격에 대해 대상은 [내성 굴림](../../core-rules/saving-throws.md)을 굴려 상태를 피할 수 있다. 내성 굴림의 [난이도](../../core-rules/dice-rolls.md)(DC)는 [주문 내성 난이도](../../spells/spells.md)와 비슷하게 계산하되 두 가지가 다르다. 첫째, [주문 시전 능력치 수정치](../../spells/spells.md) 대신 근력과 민첩 중 더 높은 쪽의 [능력치 수정치](../../core-rules/abilities.md)를 쓴다. 둘째, 각 무기 행동은 어디에도 표시되지 않는 고유한 난이도 보너스를 줄 수 있으며, 가장 흔한 값은 +2이다. 이를 수식으로 나타내면 다음과 같다.

무기 행동 난이도 = 8 + [숙련 보너스](../../core-rules/proficiency.md) + [근력](../../core-rules/abilities/strength.md) 또는 [민첩](../../core-rules/abilities/dexterity.md) 수정치 + 무기 행동 고유의 난이도 보너스

일부 무기 행동은 대신 **혼합 난이도**를 사용한다. 혼합 난이도는 사용자의 주문 내성 난이도와 +2 보너스를 더한 무기 행동 난이도 중 더 높은 쪽을 쓴다. 다른 고유 무기 행동 중에는 항상 주문 내성 난이도를 쓰는 것도 있다. 어느 경우든 난이도의 종류와 고유 보너스는 아래 표에 적혀 있다.

패치 5 이전에는 무기 행동의 기본 난이도가 10이었지만 사용자의 숙련 보너스를 난이도에 더하지 않았기 때문에, 5레벨에 숙련 보너스가 오른 뒤에는 전체 난이도가 지금보다 낮았다. 패치 5 이후 위의 공식으로 변경되었다.

## 기본 무기 행동

다음 무기 행동은 무기 종류에 따라 부여된다. 해당 분류의 모든 무기에는 명시된 무기 행동이 있다.

### 기본 근접 무기 행동

| 무기 행동 | 관련 무기 | 비용 | 효과 | 피해 |
|---|---|---|---|---|
| [척추 꺾기](backbreaker.md) | [전쟁망치](../../equipment/other/warhammers.md)<br> [대형 망치](../../equipment/other/mauls.md) | [행동](../../core-rules/resources.md) | [넘어짐](../../conditions/prone.md) 유발 • [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도<br>• 지속 시간: 2턴 | **1d4** + [근력 또는 민첩 수정치](../../core-rules/damage.md) • 무기의 피해 유형을 따름 |
| [대비 (근접)](brace-melee.md) | [글레이브](../../equipment/other/glaives.md)<br> [파이크](../../equipment/other/pikes.md) | 6 m (20 ft) [이동 속도](../../core-rules/resources.md) | 근접 피해 굴림을 다시 굴려 더 높은 값을 적용 • 지속 시간: 1턴 | - |
| [가르기](cleave.md) | [전투 도끼](../../equipment/other/battleaxes.md)<br> [대형 도끼](../../equipment/other/greataxes.md)<br> [미늘창](../../equipment/other/halberds.md)<br> [대검](../../equipment/other/greatswords.md) | [행동](../../core-rules/resources.md) | 최대 3개 대상 타격 • 효과 범위: 2 m (7 ft) 원뿔 | 절반의 무기 피해 • [신성한 강타](divine-smite.md)나 [대형 무기의 달인](../passive/great-weapon-master-all-in.md) 등의 추가 피해는 절반이 되지 않음 |
| [뇌진탕 내려치기](concussive-smash.md) | [모닝스타](../../equipment/other/morningstars.md)<br> [곤봉](../../equipment/other/clubs.md)<br> [가벼운 망치](../../equipment/other/light-hammers.md)<br> [철퇴](../../equipment/other/maces.md)<br> [전쟁망치](../../equipment/other/warhammers.md)<br> [대형 곤봉](../../equipment/other/greatclubs.md)<br> [대형 망치](../../equipment/other/mauls.md) [도리깨](../../equipment/other/flails.md) | [행동](../../core-rules/resources.md) | [멍해짐](../../conditions/dazed.md) 유발 • [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 혼합 난이도<br>• 지속 시간: 2턴 | 무기 피해 |
| [불구의 일격](maiming-strike.md) | [전쟁 곡괭이](../../equipment/other/war-picks.md)<br> [전투 도끼](../../equipment/other/battleaxes.md) | [행동](../../core-rules/resources.md) | [불구](../../conditions/maimed.md) 유발 • [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도 + 2<br>• 지속 시간: 2턴 | **1d4** + [근력 또는 민첩 수정치](../../core-rules/damage.md) • 무기의 피해 유형을 따름 |
| [무장 해제 일격](disarming-strike.md) | [삼지창](../../equipment/other/tridents.md) | [행동](../../core-rules/resources.md) | 대상이 무기를 떨어뜨림 • [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도 + 2 | **1d4** + [근력 또는 민첩 수정치](../../core-rules/damage.md) • 무기의 피해 유형을 따름 |
| [현란한 공격](flourish.md) | [시미터](../../equipment/other/scimitars.md)<br> [소검](../../equipment/other/shortswords.md)<br> [레이피어](../../equipment/other/rapiers.md) | [추가 행동](../../core-rules/resources.md) | [균형 상실](../../conditions/off-balance.md) 유발 • [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도 + 2<br>• 지속 시간: 2턴 | 1d4 [타격](../../core-rules/damage-types/bludgeoning.md) • 비살상 피해 |
| [심장 정지](heartstopper.md) | [모닝스타](../../equipment/other/morningstars.md) | [행동](../../core-rules/resources.md) | [흉부 외상](../../conditions/chest-trauma.md) 유발 • [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도 + 2<br>• 지속 시간: 2턴 | **1d4** + [근력 또는 민첩 수정치](../../core-rules/damage.md) • 무기의 피해 유형을 따름 |
| [찢기](lacerate.md) | [손도끼](../../equipment/other/handaxes.md)<br> [낫](../../equipment/other/sickles.md)<br> [시미터](../../equipment/other/scimitars.md)<br> [전투 도끼](../../equipment/other/battleaxes.md)<br> [장검](../../equipment/other/longswords.md)<br> [글레이브](../../equipment/other/glaives.md)<br> [대형 도끼](../../equipment/other/greataxes.md)<br> [대검](../../equipment/other/greatswords.md)<br> [미늘창](../../equipment/other/halberds.md) | [행동](../../core-rules/resources.md) | [출혈](../../conditions/bleeding.md) 유발 • [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도 + 2<br>• 지속 시간: 2턴 | 무기 피해 |
| [관통 타격](piercing-strike.md) | [단검](../../equipment/other/daggers.md)<br> [레이피어](../../equipment/other/rapiers.md)<br> [소검](../../equipment/other/shortswords.md)<br> [삼지창](../../equipment/other/tridents.md)<br> [파이크](../../equipment/other/pikes.md)<br> [투창](../../equipment/other/javelins.md) | [행동](../../core-rules/resources.md) | [벌어진 상처](../../conditions/gaping-wounds.md) 유발 • [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도 + 2<br>• 지속 시간: 2턴 | 무기 피해 |
| [칼자루 타격](pommel-strike.md) | [장검](../../equipment/other/longswords.md)<br> [대검](../../equipment/other/greatswords.md) | [추가 행동](../../core-rules/resources.md) | [멍해짐](../../conditions/dazed.md) 유발 • [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도 + 2<br>• 지속 시간: 2턴 | 1d4 [타격](../../core-rules/damage-types/bludgeoning.md) • 비살상 피해 |
| [준비](prepare.md) | [대형 도끼](../../equipment/other/greataxes.md) | 6 m (20 ft) [이동 속도](../../core-rules/resources.md) | 이번 턴 근접 공격에 추가 피해 | [근력 수정치](../../core-rules/abilities.md) [참격](../../core-rules/damage-types/slashing.md) |
| [돌진 공격](rush-attack.md) | [장검](../../equipment/other/longswords.md)<br> [창](../../equipment/other/spears.md)<br> [삼지창](../../equipment/other/tridents.md)<br> [글레이브](../../equipment/other/glaives.md)<br> [미늘창](../../equipment/other/halberds.md)<br> [파이크](../../equipment/other/pikes.md) | [행동](../../core-rules/resources.md)<br>+<br> [이동 속도](../../core-rules/resources.md) | 최대 9 m (30 ft) 거리까지 돌진<br>[균형 상실](../../conditions/off-balance.md) 유발 • [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도<br>• 지속 시간: 2턴 | **1d4** + [근력 또는 민첩 수정치](../../core-rules/damage.md) • 무기의 피해 유형을 따름 |
| [끈기](../passive/tenacity.md) | [모닝스타](../../equipment/other/morningstars.md)<br> [대형 곤봉](../../equipment/other/greatclubs.md)<br> [대형 망치](../../equipment/other/mauls.md) [도리깨](../../equipment/other/flails.md) | [반응](../../core-rules/resources.md) | 빗나가도 피해를 줌 • 재충전: 무제한 사용 | [근력 수정치](../../core-rules/abilities.md) [타격](../../core-rules/damage-types/bludgeoning.md) • 최소 1 피해 |
| [넘어뜨리기](topple.md) | [육척봉](../../equipment/other/quarterstaves.md) | [행동](../../core-rules/resources.md) | [넘어짐](../../conditions/prone.md) 유발 • [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도 + 2<br>• 지속 시간: 1턴 | 1d4 [타격](../../core-rules/damage-types/bludgeoning.md) • 비살상 피해 |
| [약화의 일격](weakening-strike.md) | [레이피어](../../equipment/other/rapiers.md)<br> [전쟁 곡괭이](../../equipment/other/war-picks.md)<br> [전쟁망치](../../equipment/other/warhammers.md) [도리깨](../../equipment/other/flails.md) | [행동](../../core-rules/resources.md) | [약한 악력](../../conditions/weak-grip.md) 유발 • [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도 + 2<br>• 지속 시간: 2턴 | **1d4** + [근력 또는 민첩 수정치](../../core-rules/damage.md) • 무기의 피해 유형을 따름<br>• 비살상 피해 |

### 기본 원거리 무기 행동

| 무기 행동 | 관련 무기 | 비용 | 효과 | 피해 |
|---|---|---|---|---|
| [대비 (원거리)](brace-ranged.md) | [헤비 크로스보우](../../equipment/other/heavy-crossbows.md)<br> [장궁](../../equipment/other/longbows.md) | 6 m (20 ft) [이동 속도](../../core-rules/resources.md) | 원거리 피해 굴림을 다시 굴려 더 높은 값을 적용 • 지속 시간: 1턴 | - |
| [힘줄 끊기 사격](hamstring-shot.md) | [단궁](../../equipment/other/shortbows.md) <br> [장궁](../../equipment/other/longbows.md) | [행동](../../core-rules/resources.md) | [힘줄 끊김](../../conditions/hamstrung.md) 유발 • [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도 + 2<br>• 지속 시간: 2턴 | 무기 피해 |
| [기동성 사격](mobile-shot.md) | [핸드 크로스보우](../../equipment/other/hand-crossbows.md) | [추가 행동](../../core-rules/resources.md) | [질주](dash.md)나 [퇴각](disengage.md) 사용 후 추가 행동으로 공격 | 무기 피해 |
| [관통 사격](piercing-shot.md) | [헤비 크로스보우](../../equipment/other/heavy-crossbows.md)<br> [라이트 크로스보우](../../equipment/other/light-crossbows.md)<br> [핸드 크로스보우](../../equipment/other/hand-crossbows.md) | [행동](../../core-rules/resources.md) | [벌어진 상처](../../conditions/gaping-wounds.md) 유발 • [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도 + 2<br>• 지속 시간: 2턴 | 무기 피해 |

## 고유 무기 행동

다음 무기 행동은 특정 무기에서만 사용할 수 있다. 이 행동들은 무기 분류에 따른 기본 무기 행동에 더해 부여된다.

### 고유 근접 무기 행동

| 무기 행동 | 관련 무기 | 비용 | 효과 | 피해 |
|---|---|---|---|---|
| [절대적인 힘](absolute-power.md) | [신앙파괴자](../../equipment/weapons/faithbreaker.md) | [행동](../../core-rules/resources.md) | 대상을 5 m (17 ft) 밀어냄 • [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 주문 내성 난이도 | 무기 피해<br> + 근력 수정치<br> + 1d6 [역장](../../core-rules/damage-types/force.md) |
| [피 묻은 돈](blood-money.md) | [운명의 장난](../../equipment/weapons/twist-of-fortune.md) | [행동](../../core-rules/resources.md) | 대상이 지닌 금화의 양에 따라 추가 피해 • 이 공격으로 대상의 금화가 소모됨 | 무기 피해<br> + 금화 300당 숙련 보너스 |
| [피의 희생](blood-sacrifice.md) | [의식 단검](../../equipment/weapons/ritual-dagger.md) | [추가 행동](../../core-rules/resources.md) | 자신에게 1d4 [참격](../../core-rules/damage-types/slashing.md) 피해. 자신에게 [축복](../../conditions/bless-condition.md) 적용. • 지속 시간: 1턴 | - |
| [거대한 맹공](colossal-onslaught.md) | [조고랄의 대검](../../equipment/weapons/jorgorals-greatsword.md) | [행동](../../core-rules/resources.md) | 직선상의 여러 대상 타격 • 효과 범위: 6 m (20 ft) 직선 | 무기 피해<br> + 숙련 보너스 |
| [부식성 타격](corrosive-strike.md) | [부식성 도리깨](../../equipment/weapons/corrosive-flail.md) | [행동](../../core-rules/resources.md) | 대상 주위에 [산성](../../core-rules/surfaces/acid-surface.md) 웅덩이 생성 • [방어력](../../core-rules/armour-class.md) 2 감소<br>• 효과 범위: 3 m (10 ft) 반경<br>• 지속 시간: 3턴 | 무기 피해<br> + 숙련 보너스 [산성](../../core-rules/damage-types/acid.md) |
| [왕관의 일격](crowning-strike.md) | [억압받는 영혼의 검](../../equipment/weapons/blade-of-oppressed-souls.md) | [행동](../../core-rules/resources.md) | [광기의 왕관](../../conditions/crown-of-madness-condition.md) 유발 • [지능](../../core-rules/abilities/intelligence.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도 + 2<br>• 지속 시간: 3턴 | 무기 피해<br> + 숙련 보너스 [정신](../../core-rules/damage-types/psychic.md) |
| [여명 폭발 타격](dawnburst-strike.md) | [신성한 별](../../equipment/weapons/the-sacred-star.md) | [행동](../../core-rules/resources.md) | 효과 범위 내에 [실명](../../conditions/blinded.md) 유발 • [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도 + 2<br>• 효과 범위: 3 m (10 ft) 반경<br>• 지속 시간: 3턴 | 무기 피해<br> + 숙련 보너스 [광휘](../../core-rules/damage-types/radiant.md) |
| [결투자의 열의](duellers-enthusiasm.md) | [결투가의 특권](../../equipment/weapons/duellists-prerogative.md) | [추가 행동](../../core-rules/resources.md) | 쌍수 무기를 들고 있지 않으면 이 무기로 추가 공격 • 재충전: 턴마다 | 무기 피해 |
| [어둠의 경계](edge-of-darkness.md) | [샤의 저녁의 창](../../equipment/weapons/shars-spear-of-evening.md) | [행동](../../core-rules/resources.md) | [어둠](../../core-rules/surfaces/darkness-cloud.md) 구름을 생성하고 안의 모든 대상을 타격 • 효과 범위: 3 m (10 ft) 반경<br>• 지속 시간: 3턴 | 무기 피해 |
| [거대한 가르기](gargantuan-cleave.md) | [매우 무거운 대도끼](../../equipment/weapons/very-heavy-greataxe.md) | [행동](../../core-rules/resources.md) | 최대 3개 대상 타격 • 효과 범위: 2 m (7 ft) 원뿔 자신에게 [균형 상실](../../conditions/off-balance-gargantuan-cleave.md) 유발 • 지속 시간: 1턴 | 절반의 무기 피해<br> + 1d6 [참격](../../core-rules/damage-types/slashing.md) • [대형 무기의 달인](../../feats/feats.md) 등의 추가 피해는 절반이 되지 않음 |
| [그랜드 슬램](grand-slam.md) | [시체분쇄기](../../equipment/weapons/corpsegrinder.md) | [행동](../../core-rules/resources.md)<br>[1] | 효과 범위 내 적에게 피해를 주고 밀어냄 • 일반 [밀치기](shove.md) 거리만큼 밀어냄<br>• [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도 + 2<br>• 효과 범위: 3 m (10 ft) 반경 | 무기 피해<br> + 숙련 보너스 [천둥](../../core-rules/damage-types/thunder.md) |
| [지옥화염 가르기](../../spells/level-0/hellflame-cleave.md) | [지옥불 대도끼](../../equipment/weapons/hellfire-greataxe.md) | [행동](../../core-rules/resources.md)<br>[1] | 여러 대상을 타격하고 [들끓는 지옥불](../../conditions/roiling-hellfire.md) 유발 • [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 주문 내성 난이도<br>• 효과 범위: 3 m (10 ft) 원뿔<br>• [지옥불](../../core-rules/surfaces/hellfire.md) 지면 효과 생성 | 무기 피해<br> + 2d6 [화염](../../core-rules/damage-types/fire.md) |
| [조용히 해!](hush-you.md) | [마녀파괴자](../../equipment/weapons/witchbreaker.md) | [행동](../../core-rules/resources.md) | [침묵](../../conditions/silenced.md) 유발 • [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도 + 2<br>• 지속 시간: 2턴 | 무기 피해<br> + 숙련 보너스 |
| [달빛 나비](moonlight-butterflies.md) | [달빛 글레이브](../../equipment/weapons/moonlight-glaive.md) | [행동](../../core-rules/resources.md) | [달빛 나비](../../spells/areas/moonlight-butterflies-area.md) 범위 생성 • 안에 있는 크리처를 상대로 [이점](../../core-rules/advantage.md) 제공<br>• 효과 범위: 2 m (7 ft) 반경<br>• 지속 시간: 3턴 | 무기 피해<br> + 숙련 보너스<br> + 숙련 보너스 [정신](../../core-rules/damage-types/psychic.md) |
| [살점 가르기](part-the-flesh.md) | [살점 찢개](../../equipment/weapons/fleshrender.md) | [행동](../../core-rules/resources.md) | [찢긴 살점](../../conditions/rended-flesh.md) 유발 • [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도 + 2<br>• 지속 시간: 3턴 | 무기 피해<br> + 숙련 보너스 [사령](../../core-rules/damage-types/necrotic.md) |
| [완벽하게 균형 잡힌 일격](perfectly-balanced-strike.md) | [벨름](../../equipment/weapons/belm.md) | [추가 행동](../../core-rules/resources.md) | 주 무기 손의 무기로 공격 • 벨름을 보조 손에 장착했다면 벨름으로 공격하지 않는다.<br>• 재충전: 턴마다 | 무기 피해 |
| [팔라 알루브: 비명](phalar-aluve-shriek.md) | [팔라 알루브](../../equipment/weapons/phalar-aluve.md) | [행동](../../core-rules/resources.md)<br>[1] | 주변 적에게 디버프를 거는 오라 생성 • 영향을 받는 적은 공격받을 때 1d4 [천둥](../../core-rules/damage-types/thunder.md) 추가 피해를 받음<br>• 영향을 받는 적은 모든 내성 굴림에 -1d4 페널티를 받음<br>• 효과 범위: 6 m (20 ft) 반경<br>• 지속 시간: 5턴 | - |
| [팔라 알루브: 노래](phalar-aluve-sing.md) | [팔라 알루브](../../equipment/weapons/phalar-aluve.md) | [행동](../../core-rules/resources.md)<br>[1] | 주변 아군을 강화하는 오라 생성 • 영향을 받는 아군은 명중 굴림과 내성 굴림에 1d4 보너스를 받음<br>• 효과 범위: 6 m (20 ft) 반경<br>• 지속 시간: 5턴 | - |
| [독 안개](poison-mist.md) | [논쟁 해결사](../../equipment/weapons/argument-solver.md) | [행동](../../core-rules/resources.md) | [중독](../../conditions/poisoned.md)을 유발하는 [독 구름](../../core-rules/surfaces/poison-cloud.md) 생성 • [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 주문 내성 난이도<br>• 효과 범위: 1.5 m (5 ft) 반경<br>• 지속 시간: 3턴 | 무기 피해<br> + 숙련 보너스<br> + 숙련 보너스 [독](../../core-rules/damage-types/poison.md) |
| [불경한 징벌](profane-scourge.md) | [언데드의 파멸](../../equipment/weapons/the-undead-bane.md) | [행동](../../core-rules/resources.md) | [언데드](../../races/undead.md)와 [악마](../../races/fiend.md)에게 [억압](../../conditions/bane-condition.md) 유발 • [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도 + 2<br>• 지속 시간: 3턴<br>• 다른 크리처 유형에는 효과 없음 | 무기 피해<br> + 숙련 보너스<br> + 2d6 [참격](../../core-rules/damage-types/slashing.md) (언데드와 악마 상대로만) |
| [칼날 돌풍](razor-gale.md) | [라레시안의 분노](../../equipment/weapons/larethians-wrath.md) | [행동](../../core-rules/resources.md) | 넓은 원뿔 안의 모든 적 타격 • 효과 범위: 4 m (13 ft) 원뿔 | 무기 피해<br> + 숙련 보너스 |
| [활력의 일격](revitalising-strike.md) | [호피](../../equipment/weapons/hoppy.md) | [행동](../../core-rules/resources.md) | 자신의 [생명력](../../core-rules/hit-points.md) 1d6 치유 | 무기 피해<br> + 숙련 보너스 [사령](../../core-rules/damage-types/necrotic.md) |
| [타오르는 피](searing-blood.md) | [파열의 칼날](../../equipment/weapons/rupturing-blade.md) | [행동](../../core-rules/resources.md) | [연소](../../conditions/burning.md)와 [출혈](../../conditions/bleeding.md) 유발 • [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도 + 2<br>• 지속 시간: 2턴<br>• 두 상태는 내성 굴림을 따로 굴림 자신에게 1d6 [참격](../../core-rules/damage-types/slashing.md) 피해 | 무기 피해<br> + 숙련 보너스 [화염](../../core-rules/damage-types/fire.md)<br> + 1d6 [화염](../../core-rules/damage-types/fire.md) |
| [영혼파괴자](soulbreaker.md) | [영혼파괴자 대검](../../equipment/weapons/soulbreaker-greatsword.md)<br>[아스트랄계의 은검](../../equipment/weapons/silver-sword-of-the-astral-plane.md) | [행동](../../core-rules/resources.md) | [기절](../../conditions/stunned.md) 유발 • [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도 + 2<br>• 지속 시간: 2턴 | 무기 피해<br> + 숙련 보너스 [정신](../../core-rules/damage-types/psychic.md) |
| [그림자에 젖은 일격](shadowsoaked-blow.md) | [움켜쥐는 그림자의 검](../../equipment/weapons/sword-of-clutching-umbra.md)<br>[집행관의 시미터](../../equipment/weapons/justiciars-scimitar.md) | [행동](../../core-rules/resources.md) | [숨기](../../conditions/hiding.md)를 잃지 않고 공격 가능 | 무기 피해<br> + 숙련 보너스<br> + 1d6 [정신](../../core-rules/damage-types/psychic.md) |
| [큰 놈 쓰러뜨리기](topple-the-big-folk.md) | [발두란의 거인 학살자](../../equipment/weapons/baldurans-giantslayer.md) | [행동](../../core-rules/resources.md) | 대형 이상의 대상에게 [넘어짐](../../conditions/prone.md) 유발 • [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도 + 2<br>• 지속 시간: 2턴 | 무기 피해<br> + 숙련 보너스<br> + 2d6 (대상이 대형 이상일 때) |
| [속박 해제 일격](unshackling-strike.md) | [오르페우스의 망치](../../equipment/weapons/orphic-hammer.md) | [행동](../../core-rules/resources.md) | [포박](../../conditions/restrained.md), [마비](../../conditions/paralysed.md), [기절](../../conditions/stunned.md) 제거 • 재충전: 무제한 사용 | - |
| [회오리 공격](whirlwind-attack-weapon-action.md) | [춤추는 산들바람](../../equipment/weapons/the-dancing-breeze.md)<br>[벨름](../../equipment/weapons/belm.md) | [행동](../../core-rules/resources.md) | 반경 내 모든 적 타격 • 효과 범위: 2 m (7 ft) 반경 | 무기 피해 |
| [산들바람 파쇄](zephyr-break.md) | [니룰나](../../equipment/weapons/nyrulna.md) | [행동](../../core-rules/resources.md)<br>[1] | 직선상의 모든 크리처 타격. [균형 상실](../../conditions/off-balance.md)을 유발하고 대상을 5 m (17 ft) 밀어냄 • [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 주문 내성 난이도<br>• 효과 범위: 12 m (40 ft) 직선<br>• 지속 시간: 2턴<br>• 내성 굴림 성공 시 절반의 피해 | 6d6 [천둥](../../core-rules/damage-types/thunder.md) |
| [산들바람 섬광](zephyr-flash.md) | [니룰나](../../equipment/weapons/nyrulna.md) | [행동](../../core-rules/resources.md)<br>[1] | 최대 12 m (40 ft) 앞으로 돌진하며 경로상의 모든 적 타격. [출혈](../../conditions/bleeding.md)을 유발하고 대상을 2 m (7 ft) 밀어냄 • [난이도](../../core-rules/dice-rolls.md) 15 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 지속 시간: 3턴<br>• 내성 굴림 성공 시 절반의 피해 | 6d8 [천둥](../../core-rules/damage-types/thunder.md) |

### 고유 원거리 무기 행동

| 무기 행동 | 관련 무기 | 비용 | 효과 | 피해 |
|---|---|---|---|---|
| [비전 탄약](arcane-ammunition.md) | [비전 역장의 석궁](../../equipment/weapons/crossbow-of-arcane-force.md) | [추가 행동](../../core-rules/resources.md) | 이 무기의 피해가 1d4 [역장](../../core-rules/damage-types/force.md) 증가 • 지속 시간: 1턴 | - |
| [실명 사격](blinding-shot.md) | [뜻밖의 일격](../../equipment/weapons/least-expected.md) | [행동](../../core-rules/resources.md) | [실명](../../conditions/blinded.md) 유발 • [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도 + 2<br>• 지속 시간: 2턴 | 무기 피해<br> + 숙련 보너스 |
| [천상의 빛줄기](bolt-of-celestial-light.md) | [곤트르 마엘](../../equipment/weapons/gontr-mael.md) | [행동](../../core-rules/resources.md) | 이 무기의 피해가 1d4 [광휘](../../core-rules/damage-types/radiant.md) 증가 • 지속 시간: 10턴 [공포](../../conditions/frightened.md) 유발 • [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도<br>• 지속 시간: 2턴 | 무기 피해<br> + 숙련 보너스<br> + 1d8 [광휘](../../core-rules/damage-types/radiant.md) |
| [조명 사격](illuminating-shot.md) | [조립식 아발레스트](../../equipment/weapons/fabricated-arbalest.md) | [추가 행동](../../core-rules/resources.md) | [광휘 구체](../../conditions/radiating-orb.md) 유발 • 지속 시간: 2턴<br>• 재충전: 무제한 사용 | 1d4 [관통](../../core-rules/damage-types/piercing.md) • [명사수](../../feats/feats.md)를 포함한 대부분의 피해 보너스가 적용되지 않음 |
| [밀치기 공격](pushing-attack-titanstring-bow.md) | [타이탄 시위 활](../../equipment/weapons/titanstring-bow.md) | [행동](../../core-rules/resources.md) | 대상을 4.5 m (15 ft) 밀어냄 • [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도 | 무기 피해 |
| [악인 재배치](reposition-malefactor.md) | [지옥불 엔진 석궁](../../equipment/weapons/hellfire-engine-crossbow.md) | [행동](../../core-rules/resources.md)<br>[1] | 대상을 자신 쪽으로 9 m (30 ft) 끌어당김 • [난이도](../../core-rules/dice-rolls.md) 15 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 재충전: 무제한 사용 | 절반의 무기 피해 • [명사수](../../feats/feats.md)를 포함한 대부분의 피해 보너스가 적용되지 않음 |
| [신성한 탄약](sacred-munitions.md) | [간드렐의 염원](../../equipment/weapons/gandrels-aspiration.md) | [추가 행동](../../core-rules/resources.md) | 이 무기에 마법을 걸어 [언데드](../../races/undead.md)에게 [퇴치됨](../../conditions/turned.md) 유발 • 강화 효과는 1턴 지속<br>• [퇴치됨](../../conditions/turned.md)은 3턴 지속<br>• [언데드 파괴](../passive/destroy-undead.md)가 있으면 공격이 언데드에게 4d6 [광휘](../../core-rules/damage-types/radiant.md) 추가 피해를 줌 | - |

### NPC 전용 무기 행동

이 무기 행동들은 보통 특정 크리처만 구할 수 있고 특정 크리처만 지니고 다니는 무기에 붙어 있다. 따라서 플레이어 캐릭터가 악용 없이 이 무기 행동을 쓰는 방법은 해당 무기를 든 크리처를 소환하는 것뿐이다.

| 무기 행동 | 관련 무기 | 비용 | 효과 | 피해 |
|---|---|---|---|---|
| [전기가 흐르는 도리깨](electrified-flail.md) | [소용돌이의 도리깨](../../equipment/weapons/flail-of-the-vortex.md) | [행동](../../core-rules/resources.md) | [기절](../../conditions/stunned.md) 유발 • [난이도](../../core-rules/dice-rolls.md) 13 [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 지속 시간: 2턴<br>• 재충전: 무제한 사용 | 무기 피해<br> + 1d10 [번개](../../core-rules/damage-types/lightning.md) |
| [겨울의 일격](hiemal-strike.md) | [심연의 삼지창](../../equipment/weapons/trident-of-the-depths.md) | [행동](../../core-rules/resources.md) | [오한](../../conditions/chilled.md) 유발 • [난이도](../../core-rules/dice-rolls.md) 13 [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 지속 시간: 2턴<br>• 재충전: 무제한 사용 | 무기 피해<br> + 1d10 [냉기](../../core-rules/damage-types/cold.md) |
| [과열](overheat.md) | [아제르 워해머](../../equipment/weapons/azer-warhammer.md) | [추가 행동](../../core-rules/resources.md) | 효과 범위 내에 [맹렬한 연소](../../conditions/burning-fiercely.md) 유발 • [난이도](../../core-rules/dice-rolls.md) 15 [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 효과 범위: 2 m (7 ft) 반경<br>• 지속 시간: 3턴 | 1d10 [화염](../../core-rules/damage-types/fire.md) |
| [작열 일격](scorching-strike.md) | [불씨의 시미터](../../equipment/weapons/scimitar-of-cinder.md) | [행동](../../core-rules/resources.md) | [연소](../../conditions/burning.md) 유발 • [난이도](../../core-rules/dice-rolls.md) 13 [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 지속 시간: 2턴<br>• 재충전: 무제한 사용 | 무기 피해<br> + 1d10 [화염](../../core-rules/damage-types/fire.md) |

### 사용할 수 없는 무기 행동

이 무기 행동들은 일반적인 게임 플레이로는 더 이상 구할 수 없는 무기에 붙어 있다. 서드파티 도구를 통해서는 여전히 사용할 수 있다.

| 무기 행동 | 관련 무기 | 비용 | 효과 | 피해 |
|---|---|---|---|---|
| [눈 깜짝할 사이의 볼트](blink-of-an-eye-bolt.md) | [신속의 라이트 크로스보우](../../equipment/weapons/light-crossbow-of-speed.md) | [추가 행동](../../core-rules/resources.md) | 이 무기로 추가 행동 공격 • 재충전: 턴마다 | 무기 피해 |
| [피 찢기](bloodrender.md) | [꿰뚫는 자](../../equipment/weapons/the-impaler.md) | [행동](../../core-rules/resources.md) | 자신에게 [피 찢기](../../conditions/bloodrender-condition.md) 적용 • 지속 시간: 3턴 | 무기 피해<br> + 숙련 보너스 |
| [혹한의 칼날](frigid-blade.md) | [알란드라의 압도](../../equipment/weapons/allandras-whelm.md) | [행동](../../core-rules/resources.md) | [동상](../../conditions/frostbitten.md) 유발 • [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도 + 2<br>• 지속 시간: 3턴 | 무기 피해<br> + 숙련 보너스 [냉기](../../core-rules/damage-types/cold.md) |
| [머리 깨기](headcrack.md) | [슬링](../../equipment/weapons/sling.md) | [행동](../../core-rules/resources.md) | [멍해짐](../../conditions/dazed.md) 유발 • [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)<br>• 무기 행동 난이도<br>• 지속 시간: 2턴 | 무기 피해 • 비살상 피해 |
| [우위 밀어붙이기](press-the-advantage.md) | [조합 도끼](../../equipment/weapons/combination-axe.md) | [추가 행동](../../core-rules/resources.md) | [치명타](../../core-rules/critical-hit.md)를 낸 뒤 주 무기 손의 무기로 추가 행동 공격 가능 | 무기 피해 |
| [굳건한 일격](steadfast-strike.md) | [굳건한 대형 망치](../../equipment/weapons/steadfast-maul.md) | [행동](../../core-rules/resources.md) | 추가 효과 미구현 | 무기 피해<br> + 숙련 보너스 |

## 무기 행동이 유발하는 상태

| 상태 | 유발 행동 / 내성 굴림 | 내성 굴림 페널티 | 추가 효과 | 제거 방법 |
|---|---|---|---|---|
| [출혈](../../conditions/bleeding.md) | • [찢기](lacerate.md) (건강) | • [건강](../../core-rules/abilities/constitution.md) | 2턴 동안 턴마다 2 [참격](../../core-rules/damage-types/slashing.md) 피해 | 치유 |
| [흉부 외상](../../conditions/chest-trauma.md) | • [심장 정지](heartstopper.md) (건강) | • [건강](../../core-rules/abilities/constitution.md) | 2턴 동안 [행동](../../core-rules/resources.md) 1회 감소 | 치유 |
| [불구](../../conditions/maimed.md) | • [무력화 일격](maiming-strike.md) (건강) | • [민첩](../../core-rules/abilities/dexterity.md) | [이동 속도](../../core-rules/resources.md)가 0으로 감소 | 치유 |
| [멍해짐](../../conditions/dazed.md) | • [뇌진탕 내려치기](concussive-smash.md) (건강)<br>• [칼자루 타격](pommel-strike.md) (건강) | • [지혜](../../core-rules/abilities/wisdom.md) | 반응을 할 수 없고, [방어력](../../core-rules/armour-class.md)에 민첩 보너스를 받지 못함 | 아군의 [돕기](help.md) |
| [벌어진 상처](../../conditions/gaping-wounds.md) | • [관통 사격](piercing-shot.md) (건강)<br>• [관통 타격](piercing-strike.md) (건강) | - | 2턴 동안 공격받을 때 2 [관통](../../core-rules/damage-types/piercing.md) 피해를 추가로 받음 | 치유 |
| [힘줄 끊김](../../conditions/hamstrung.md) | • [힘줄 끊기 사격](hamstring-shot.md) (건강) | - | [이동 속도](../../core-rules/resources.md) 절반 | 치유 |
| [균형 상실](../../conditions/off-balance.md) | • [돌진 공격](rush-attack.md) (근력)<br>• [현란한 공격](flourish.md) (민첩) | • [근력](../../core-rules/abilities/strength.md)<br>• [민첩](../../core-rules/abilities/dexterity.md) | 공격자에게 [이점](../../core-rules/advantage.md) | 아군의 [돕기](help.md) 또는 피해를 받음 |
| [넘어짐](../../conditions/prone.md) | • [넘어뜨리기](topple.md) (근력)<br>• [척추 꺾기](backbreaker.md) (민첩) | • [근력](../../core-rules/abilities/strength.md)<br>• [민첩](../../core-rules/abilities/dexterity.md) | 근처의 공격자에게 [이점](../../core-rules/advantage.md) | [이동 속도](../../core-rules/resources.md)의 절반 사용 |
| [약한 악력](../../conditions/weak-grip.md) | • [약화의 일격](weakening-strike.md) (근력) | • [근력](../../core-rules/abilities/strength.md)<br>• [민첩](../../core-rules/abilities/dexterity.md) | 공격에 [불리점](../../core-rules/advantage.md) | 아군의 [돕기](help.md) |

## 버그

조건 검사가 잘못 코딩되어 있어, NPC는 어떤 [난이도](../../core-rules/difficulty.md) 모드에서도 기본 무기 행동(끈기 제외)을 *전혀* 사용할 수 없다.

## 비고 및 각주

1. ↑ 1.0 1.1 1.2 1.3 1.4 1.5 1.6 이 무기 행동들은 [추가 공격](../passive/extra-attack.md)에서 공격으로 간주되지 않으며, 사용하려면 [행동](../../core-rules/resources.md)을 온전히 소모해야 한다.
