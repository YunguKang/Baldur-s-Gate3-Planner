---
id: perception
title_en: Perception
title_ko: 포착
translation: {status: draft, translator: fable, glossary: 0.1-draft}
section: core-rules/skills
source_url: https://bg3.wiki/wiki/Perception
source_revision: 421745
source_lastmod: '2026-11-26T17:47:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Skills
---

# 포착 (Perception)

**포착**은 [지혜](../abilities/wisdom.md) 기반 [기술](https://bg3.wiki/wiki/Skills)이다.

생물의 지혜 수치가 높을수록 숨겨진 물체나 생물을 찾아내는 포착 [판정](https://bg3.wiki/wiki/Abilities#Ability_checks)에 성공할 가능성이 높다.

> “ 주변 환경을 관찰합니다. 숨겨진 세부 사항을 찾아냅니다. „

— 게임 내 기술 설명

## 숙련

포착에 **숙련**된 캐릭터는 [능력 판정](https://bg3.wiki/wiki/Abilities)을 할 때 [숙련 보너스](https://bg3.wiki/wiki/Proficiency_Bonus)를 더할 수 있다.

다음 클래스는 1레벨에 **포착**을 숙련 기술로 선택할 수 있다:

- [바바리안](https://bg3.wiki/wiki/Barbarian)
- [바드](https://bg3.wiki/wiki/Bard)
- [드루이드](https://bg3.wiki/wiki/Druid)
- [파이터](https://bg3.wiki/wiki/Fighter)
- [레인저](https://bg3.wiki/wiki/Ranger)
- [로그](https://bg3.wiki/wiki/Rogue)

다음 [종족](https://bg3.wiki/wiki/Races)은 **포착**에 숙련되어 있다:

- [엘프](https://bg3.wiki/wiki/Elf)
- [드로우](https://bg3.wiki/wiki/Drow)

## 용도

### 주변 환경 포착

세계 또는 환경 포착 판정은 플레이어 캐릭터가 [함정](https://bg3.wiki/wiki/Traps), 숨겨진 용기나 장치, 매복, 그 밖의 주변 세부 사항을 감지하는 데 성공하는지 결정하는 데 쓰인다. 이는 일반 [기술 판정](https://bg3.wiki/wiki/Skill_check)이며, 플레이어 캐릭터가 감지할 수 있는 대상에 충분히 가까이 있으면 자동으로 이루어진다.

[던전 탐구자](https://bg3.wiki/wiki/Feats#Dungeon_Delver) 재주의 [던전 탐구자: 포착](https://bg3.wiki/wiki/Dungeon_Delver:_Perception)이 있는 캐릭터는 이 판정에 [이점](https://bg3.wiki/wiki/Advantage)을 얻는다.

*참고:* 이 판정은 수동 포착 판정이라고 잘못 불리기도 한다. D&D 테이블탑에서는 보통 수동 판정이지만, 발더스 게이트 3에서는 자동 굴림으로 구현되어 있다. 게임 엔진에서는 `KnowledgeCheck`라고 부른다.

이런 굴림이 이루어지면 주사위 굴림 효과음이 재생되고, 화면 구석의 작은 표시기에 성공 또는 실패가 표시된다.

### 수동 포착

[수동 판정](https://bg3.wiki/wiki/Passive_checks)은 d20을 실제로 굴리지 않는 능력 판정 또는 기술 판정이다. 대신 결과가 공식에 따라 바로 정해진다. 수동 포착 판정의 경우:

10 + [지혜](../abilities/wisdom.md) 수정치 + [숙련 보너스](https://bg3.wiki/wiki/Proficiency_bonus) (숙련된 경우) + 이점 수정치 + (그 밖의 모든 수정치)

발더스 게이트 3에서 수동 포착은 주로 플레이어가 아닌 생물이 사용하며, 플레이어 캐릭터가 [숨음](https://bg3.wiki/wiki/Hide) 상태를 유지하기 위해 해야 하는 [은신](stealth.md) 판정의 [난이도](https://bg3.wiki/wiki/Dice_rolls#d20_rolls)를 정한다. 플레이어 캐릭터가 하는 굴림은 전투 기록에 *숨기 판정*으로 표시된다.

많은 생물은 표시되지 않는 고정 포착 보너스도 가지고 있다. 예를 들어 [아울베어](https://bg3.wiki/wiki/Owlbear)는 +5 보너스, [워그](https://bg3.wiki/wiki/Worg)는 +4 보너스가 있다. 다만 적을 살펴볼 때 기술은 표시되지 않으므로, 이 정보는 게임 안에서 쉽게 확인할 수 없다.

### 은신 포착

플레이어 캐릭터가 [은신 공격](https://bg3.wiki/wiki/Stealth_attack)을 하면, 들키지 않은 상태를 유지하기 위해 은신 판정을 굴린다. 명시적으로 표시되지는 않지만, 전투 기록에 표시되는 *은신 판정*의 [난이도](https://bg3.wiki/wiki/Dice_rolls#d20_rolls)는 대상이나 목격자가 하는 능동 포착 판정으로 정해진다. 앞 절에서 언급한 생물별 고정 보너스가 적용된다.

## 보너스 및 페널티 수단

[지혜](../abilities/wisdom.md)를 올리거나 내리면 지혜 수정치(따라서 포착)도 짝수 수치마다 1씩 오르거나 내린다.

| 이름 | 보너스 또는<br> 페널티 | 비고 |
|---|---|---|
| [매복자](https://bg3.wiki/wiki/Ambusher) | 이점 |  |
| [하플링의 행운 영약](https://bg3.wiki/wiki/Elixir_of_Halfling_Luck) | 이점 | 모든 능력 판정 |
| [인간의 다재다능 영약](https://bg3.wiki/wiki/Elixir_of_Human_Versatility) | 숙련 | 모든 기술 |
| [흔들리는 의지](https://bg3.wiki/wiki/Faltering_Will) | 불리점 | 모든 지혜 능력 판정 |
| [경계의 미늘창](https://bg3.wiki/wiki/Halberd_of_Vigilance) | 이점 |  |
| [헬라이더 장궁](https://bg3.wiki/wiki/Hellrider_Longbow) | 이점 |  |
| [심판관의 대형 방패](https://bg3.wiki/wiki/Justiciar's_Greatshield) | 이점 |  |
| [영혼 인지의 가면](https://bg3.wiki/wiki/Mask_of_Soul_Perception) | +2 |  |
| [셀루네의 밤의 창](https://bg3.wiki/wiki/Sel%C3%BBne's_Spear_of_Night) | 이점 |  |
| [파수꾼의 방패](https://bg3.wiki/wiki/Sentinel_Shield) | 이점 |  |
| [변신술사의 은총 반지](https://bg3.wiki/wiki/Shapeshifter's_Boon_Ring) | +1d4 | 변신/변장 중 모든 능력 판정 |
| [상한 당밀 타르트](https://bg3.wiki/wiki/Spoiled_Treacle_Tart) | 불리점 | 모든 지능/지혜 능력 판정 |
| [감시자의 방패](https://bg3.wiki/wiki/Watcher's_Shield) | 이점 |  |

| 이름 | 보너스 또는<br> 페널티 | 비고 |
|---|---|---|
| [승천자의 물기](https://bg3.wiki/wiki/Ascendant_Bite) | -1 (대상)<br>+1 (사용자) | 모든 능력 판정 |
| [아스트랄 지식: 지혜](https://bg3.wiki/wiki/Astral_Knowledge:_Wisdom) | 숙련 |  |
| [바드의 고양감](https://bg3.wiki/wiki/Bardic_Inspiration_(class_action))<br> [전투 고양감](https://bg3.wiki/wiki/Combat_Inspiration) | +1d6<br>+1d8<br>+1d10 | 다음 능력 판정 |
| [행운 비틀기: 능력 판정 보너스](https://bg3.wiki/wiki/Bend_Luck:_Ability_Check_Bonus) | +1d4 | 모든 능력 판정 |
| [저주 부여: 지혜 불리점](https://bg3.wiki/wiki/Bestow_Curse:_Wisdom_Disadvantage) | 불리점 | 모든 지혜 능력 판정 |
| [강화 마법: 은총](https://bg3.wiki/wiki/Bolstering_Magic:_Boon) | +1d4 | 모든 능력 판정 |
| [전염: 실명병](https://bg3.wiki/wiki/Contagion:_Blinding_Sickness) | 불리점 | 모든 지혜 능력 판정 |
| [우주의 징조: 능력 판정](https://bg3.wiki/wiki/Cosmic_Omen:_Ability_Check) | +1d6 | 모든 능력 판정 |
| [신랄한 말](https://bg3.wiki/wiki/Cutting_Words) | -1d6 | 모든 능력 판정 |
| [에델의 곤충 떼](https://bg3.wiki/wiki/Ethel's_Insect_Plague) | 불리점 |  |
| [인도](https://bg3.wiki/wiki/Guidance) | +1d4 | 모든 능력 판정 |
| [주술 (지혜)](https://bg3.wiki/wiki/Hex_(Wisdom)) | 불리점 | 모든 지혜 능력 판정 |
| [향상된 바드의 고양감](https://bg3.wiki/wiki/Improved_Bardic_Inspiration_(class_action)) | +1d12 | 다음 능력 판정 |
| [곤충 떼](https://bg3.wiki/wiki/Insect_Plague) | 불리점 |  |
| [시대의 지식: 지혜](https://bg3.wiki/wiki/Knowledge_of_the_Ages:_Wisdom) | 숙련 |  |
| [올빼미의 지혜](https://bg3.wiki/wiki/Owl's_Wisdom) | 이점 | 모든 지혜 능력 판정 |
| [정신 분열](https://bg3.wiki/wiki/Psychic_Rend) | 불리점 | 모든 지능/지혜 능력 판정 |
| [흡혈귀의 물기](https://bg3.wiki/wiki/Vampire_Bite) | -1 (대상)<br>+1 (사용자) | 모든 능력 판정 |

| 이름 | 보너스 또는<br> 페널티 | 비고 |
|---|---|---|
| [야수의 면모: 독수리](https://bg3.wiki/wiki/Aspect_of_the_Beast:_Eagle) | 이점 |  |
| [가능성의 오라](https://bg3.wiki/wiki/Aura_of_Possibility_(condition)) | +10 | 모든 능력 판정 |
| [환희의 포자](https://bg3.wiki/wiki/Bliss_Spores) | +1d6 | 모든 능력 판정 |
| [흡혈 질환](https://bg3.wiki/wiki/Blood-draw_Sickness) | -1 | 모든 능력 판정 |
| [어둠의 존재의 행운](https://bg3.wiki/wiki/Dark_One's_Own_Luck) | +1d10 | 짧은 휴식마다 한 번, 모든 능력 판정 |
| [던전 탐구자: 포착](https://bg3.wiki/wiki/Dungeon_Delver:_Perception) | 이점 |  |
| [금지된 지식](https://bg3.wiki/wiki/Forbidden_Knowledge) | +1 | 모든 지혜 능력 판정 |
| [손 떼, 꽃잎아](https://bg3.wiki/wiki/Hands_Off,_Petal) | 불리점 | 모든 지혜 능력 판정 |
| [다재다능](https://bg3.wiki/wiki/Jack_of_All_Trades) | 숙련 보너스/2 | 숙련이 없는 모든 기술 |
| [빛 민감성](https://bg3.wiki/wiki/Light_Sensitivity) | 불리점 |  |
| [대가를 치름](https://bg3.wiki/wiki/Paid_the_Price) | 불리점 |  |
| [햇빛 민감성](https://bg3.wiki/wiki/Sunlight_Sensitivity) | 불리점 |  |
| [광기의 속삭임](https://bg3.wiki/wiki/Whispers_of_Madness) | 불리점 | 모든 지혜 능력 판정 |
