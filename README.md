# FH3 Backfire Flames

Новый огонь из выхлопа для **Forza Horizon 3** (Xbox-билд через **Azimuth**).
*English below.*

## Что меняет
- **Сначала синяя вспышка, потом оранжевый огненный шар** с жёлтым ядром, без розового хвоста и белой засветки, как было в ванилле.
- **Огонь дольше:** 0,6 с вместо 0,15–0,2 с.
- **Шар крупнее и круглее** (~x2), частиц больше.
- **Свечение огня на асфальте:** тёплое оранжевое и мягкое, без пересвета.
- **Текстура пламени** из нашего мода на огонь для Forza Horizon 6 (порт).
- ⚠️ **В комплекте мод «no wheel blur»:** колёса на скорости не размываются. Он лежит в том же файле, что и длительность огня (`GlobalCarAttributes.xml`).

Работает на всех машинах, у которых есть выстрелы из выхлопа.

## Требования
- Forza Horizon 3, Xbox One-билд 1.0.125, запуск через Azimuth.
- Больше ничего: ни DLL, ни загрузчиков не нужно.

## Установка
1. Закрой игру.
2. Скопируй папку `mediaoverride` из архива в папку `Mount` твоей FH3
   (это та папка, где лежит `media`, например `...\Opus_1.0.125.0_x64__8wekyb3d8bbwe\Mount\`).
   Если `mediaoverride` уже есть, соглашайся на слияние папок.
3. Запусти игру.

## Удаление
Удали из `Mount\mediaoverride` эти файлы:
```
fxparticles\xboxone\ParticlesLibrary.fxb
Particles\Materials\backfire.materialbin
Particles\Materials\backfire_blue.materialbin
Particles\Materials\backfire_purple.materialbin
Particles\Textures\fire\Swatches\FIRE_Single_Frames_DIFF_909d0b21-c9ed-459f-854c-aecbfe2b9752.swatchbin
cars\_library\GlobalCarAttributes.xml
```

## Совместимость
- Мод конфликтует с другими модами, которые заменяют эти же файлы, например `ParticlesLibrary.fxb` (моды на дым/пыль) или `GlobalCarAttributes.xml`. Работать будет тот файл, который скопирован последним.
- Нужна родная текстура пламени FH3? Не копируй файл `...\Swatches\FIRE_Single_Frames_DIFF_...swatchbin`.
- Мультиплеер не проверялся: мод только визуальный и меняет только локальные файлы.

## Для мододелов
В `tools/patches.json` лежат все правки (смещение, ванильное значение, новое значение). `tools/build_release.py` собирает мод из **твоих** ванильных файлов
и останавливается, если ванильное значение не совпадает. Так огонь можно перенести в свой `ParticlesLibrary.fxb` вместе с другими правками.

## Авторы
- Автор мода: **TheBlackHand666**
- Мод сделан вместе с ИИ-агентом **Claude Code (Claude Opus 5.5, Anthropic)**: разбор формата fxb/materialbin и шейдера огня, патчи.
- Текстура пламени взята из нашего мода на огонь для FH6. Его делали на основе ванильной текстуры FH6, доработали сами и перевели в формат FH3. Forza Horizon 3/6 и их оригинальные ассеты принадлежат Playground Games / Xbox Game Studios.
- Azimuth сделала команда Azimuth (azimuthforza.com).

---

# FH3 Backfire Flames (English)

Reworked exhaust backfire flames for **Forza Horizon 3** (Xbox build running on **Azimuth**).

**Changes:** blue flash, then an orange fireball with a yellow core (no more pink tail / white blowout) · flame lasts 0.6 s (stock 0.15–0.2 s) · bigger, rounder fireball (~2x), more particles · warm, softer ground glow · flame texture ported from our own FH6 fire mod.
⚠️ **Includes "no wheel blur"** (same file as the flame length, `GlobalCarAttributes.xml`).

**Requires:** FH3 Xbox One build 1.0.125 on Azimuth. No DLLs or loaders.

**Install:** close the game, copy `mediaoverride` into your FH3 `Mount` folder (the one containing `media`), merge folders.
**Uninstall:** delete the 6 files listed above from `Mount\mediaoverride`.
**Conflicts:** any other mod replacing `ParticlesLibrary.fxb` or `GlobalCarAttributes.xml`. Want the stock FH3 flame texture? Skip the `.swatchbin` file.
**Modders:** `tools/patches.json` + `tools/build_release.py` rebuild the mod from your own vanilla files, checking every vanilla value first.

**Credits:** mod by **TheBlackHand666**, made with the AI agent Claude Code (Claude Opus 5.5, Anthropic). Flame texture ported from our FH6 fire mod (reworked from the vanilla FH6 texture), converted to FH3's format. Forza Horizon 3/6 and their original assets belong to Playground Games / Xbox Game Studios. Azimuth by the Azimuth team.

License: the scripts in `tools/` are MIT. Game-derived files are shared for modding purposes only.
