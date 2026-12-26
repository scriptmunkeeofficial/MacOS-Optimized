# Changelog

All notable changes to the MacOS-Optimized modpack will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

---

## [1.3.1] - 2026-12-26

Adds Minecraft `26.4.1` support (`versions/26.4/`, with `acceptable-game-versions = ["26.4"]`) and rolls out **Screenshot Manager Enhanced** `v4.0.0` (`xs5bRkXn`) across `26.4.1`, `26.3`, `26.2`, `26.1.2`, and `1.21.11`. Older active versions (`1.21.1`–`1.21.10`) remain at `1.3.0`; `1.21.6` remains frozen.

**Minecraft Versions**
- `26.4.1` (new, `versions/26.4/`), `26.3`, `26.2`, `26.1.2`, `1.21.11`

**Fabric Support**
- `26.4.1`: Loader version `0.20.1` (new)
- `26.3`: Loader version `0.20.1` (unchanged)
- `26.2`: Loader version `0.20.1` (updated from `0.19.5`, required by Screenshot Manager Enhanced `v4.0.0`)
- `26.1.2`: Loader version `0.20.1` (updated from `0.19.2`, required by Screenshot Manager Enhanced `v4.0.0`)
- `1.21.11`: Loader version `0.20.1` (updated from `0.18.4`, required by Screenshot Manager Enhanced `v4.0.0`)

-----------------------

**Package Updates**

**Mods:**
- Added (`26.4.1`, `26.3`): Screenshot Manager Enhanced (`screenshot-manager-enhanced-4.0.0-26.4.jar`, `screenshot-manager-enhanced-4.0.0-26.3.jar`)
- Updated (`26.2`, `26.1.2`, `1.21.11`): Screenshot Manager Enhanced (`v2.1.0` -> `v4.0.0`; `1.21.11` jar verified Intermediary-remapped)
- Updated (`26.4.1` migrated from `26.3`):
  - 3D Skin Layers (`1.11.4-mc26.3` -> `1.12.0-mc26.4`)
  - Better Block Entities (`1.4.0+mc26.3-mod` -> `1.5.1+mc26.4`)
  - Cloth Config API (`26.3.159` -> `26.4.173`)
  - CMD + Delete (`1.5.0+mc26.3-fabric` -> `1.6.0+mc26.4-fabric`)
  - Elytra Contrails Mod (`1.6.10-26.3` -> `1.6.12-26.4`)
  - Entity Culling (`1.11.3-mc26.3` -> `1.12.3-mc26.4`)
  - [ETF] Entity Texture Features (`7.2.6-26.3-fabric` -> `7.2.11-26.4-fabric`)
  - Fabric API (`0.166.2+26.3` -> `0.170.1+26.4.1`)
  - Fabric Language Kotlin (`1.14.2+kotlin.2.4.21` -> `1.14.4+kotlin.2.5.0`)
  - ImmediatelyFast (`1.17.1+26.3` -> `1.18.1+26.4.1`)
  - Iris Shaders (`1.11.7+mc26.3` -> `1.12.5+mc26.4.1`)
  - LambDynamicLights - Dynamic Lights (`4.13.0+26.3` -> `4.14.1+26.4`)
  - Lithium (`0.26.4+mc26.3` -> `0.27.1+mc26.4`)
  - MacOS Input Fixes (`1.16` -> `1.17`)
  - Mod Menu (`21.0.1` -> `22.0.0-rc.3`, RC)
  - More Culling (`26.3-1.9.0` -> `26.4-1.10.0-beta.1`, beta)
  - Reese's Sodium Options (`2.2.6-beta.1+mc26.3` -> `2.2.9+mc26.4`)
  - Shulker Box Tooltip (`5.4.3+26.3` -> `5.4.4+26.4`)
  - Simple HUD Enhanced (`4.7.5+26.3` -> `4.7.5+26.4`, beta)
  - Simple Voice Chat (`2.6.27+26.3` -> `2.6.28+26.4.1`, beta)
  - Sodium (`0.9.3-beta.1+mc26.3` -> `0.9.4+mc26.4`)
  - Sodium Extra (`0.9.6-beta.1+mc26.3` -> `0.9.10+mc26.4.1`)
  - YetAnotherConfigLib (`3.9.7+26.3-fabric` -> `3.9.12+26.4-fabric`)
  - Zoomify (`2.17.0+mc26.3-universal` -> `2.17.2+mc26.4-universal`)
- Retained (`26.4.1`): retiNO (`1.2.0`, `minecraft >=26.3-alpha.9`), FerriteCore (`9.0.0-fabric`), Clumps (`ly-clumps-v1.1.0.jar`)
- Removed (`26.4.1` only): Capes (`1.5.10+26.3`, hard-requires `minecraft ~26.3`, pending upstream `26.4.1` release)
- Existing mods on `1.21.11`, `26.1.2`, `26.2`, `26.3`: unchanged (aside from Screenshot Manager Enhanced)

**Shaderpack Changes:**
- Updated (`26.4.1`): BSL Shaders (`BSL_v10.1.8.zip` -> `BSL_v10.1.10.zip`), Complementary Shaders - Reimagined (`r5.10` -> `r5.10.1`), Complementary Shaders - Unbound (`r5.10` -> `r5.10.1`), MakeUp - Ultra Fast (`MakeUp-UltraFast-9.6a.zip` -> `MakeUp-UltraFast-9.6b.zip`), Mellow (`Mellow v3.5.zip` -> `Mellow v3.5.1.zip`)
- Unchanged (`26.4.1`): Miniature Shader (`miniature-shader-2.19.zip`)

**Resource Pack Changes:**
- Updated (`26.4.1`): Translations for Sodium (`SodiumTranslations.zip`, Modrinth version `r92PdHXE` -> `Lb91v9dc`, `v9.6.0`)
- Unchanged (`26.4.1`): Highlighted Ores Texturepack (`Highlighted Ores.zip`)

**Config Changes:**
- Updated (`26.4.1`): `versions/26.4/config/iris.properties` (`shaderPack=Mellow v3.5.1.zip`)

---

## [1.3.0] - 2026-11-20

Unified v1.3.0 quality-of-life release adding **Screenshot Manager Enhanced** (`xs5bRkXn`, on `1.21.1`–`26.2` except `1.21.6`) and **CMD + Delete** (`xrOWVab9`, across all 9 active versions including `26.3`; `1.21.6` remains unchanged).

**Minecraft Versions**
- `26.3`, `26.2`, `26.1.2`, `1.21.11`, `1.21.10`, `1.21.8` (`1.21.7-8`), `1.21.5`, `1.21.4`, `1.21.1`

**Fabric Support**
- `26.3`: Loader version `0.20.1` (unchanged)
- `26.2`: Loader version `0.19.5` (unchanged)
- `26.1.2`: Loader version `0.19.2` (fixed invalid `0.149.0+26.1.2`)
- `1.21.11`: Loader version `0.18.4` (updated from `0.18.2`)
- `1.21.10`: Loader version `0.18.2` (updated from `0.17.3`)
- `1.21.8`: Loader version `0.17.2` (unchanged)
- `1.21.5`: Loader version `0.17.2` (updated from `0.16.14`, required by `CMD + Delete 1.4.3b`)
- `1.21.4`: Loader version `0.17.2` (updated from `0.16.9`, required by `CMD + Delete 1.4.3b`)
- `1.21.1`: Loader version `0.17.2` (updated from `0.16.7`, required by `CMD + Delete 1.4.3b`)

-----------------------

**Package Updates**

**Mods:**
- Added: Screenshot Manager Enhanced (`v2.1.0` on `1.21.11`, `26.1.2`, `26.2`; `v1.4.0` on `1.21.1`, `1.21.4`, `1.21.5`, `1.21.8`, `1.21.10`; skipped on `26.3`)
- Added: CMD + Delete (`1.5.0` on `26.1.2`, `26.2`, `26.3`; `1.4.3b` on `1.21.1`, `1.21.4`, `1.21.5`, `1.21.10`, `1.21.11` to avoid unremapped `1.5.0` Mojang-mapping crash on obfuscated `1.21.x`; `1.1.0` on `1.21.8`)
- Added (`1.21.1`): Zoomify (`2.14.2+1.21.1`) for parity with other versions
- Updated (`1.21.11`): Fabric API (`0.140.2+1.21.11` -> `0.141.6+1.21.11`, required by `CMD + Delete 1.4.3b+mc1.21.11`)
- Updated (`26.3`): Elytra Contrails Mod (`1.6.9-26.3` -> `1.6.10-26.3`), Fabric API (`0.165.0+26.3` -> `0.166.2+26.3`), Lithium (`0.26.2+mc26.3` -> `0.26.4+mc26.3`), Mod Menu (`21.0.0` -> `21.0.1`), retiNO (`1.1.0` -> `1.2.0`), Simple Voice Chat (`2.6.26+26.3` -> `2.6.27+26.3`)
- Existing mods on `1.21.1`–`26.2`: unchanged

**Shaderpack Changes:**
- Updated (`26.2`): Mellow (`Mellow Shader v3.4.zip` -> `Mellow v3.4.1a.zip`, restoring macOS compatibility)
- Updated (`26.3`): Complementary Shaders - Reimagined (`r5.9.3` -> `r5.10`), Complementary Shaders - Unbound (`r5.9.3` -> `r5.10`), MakeUp - Ultra Fast (`9.6` -> `9.6a`), Mellow (`v3.4.1a` -> `v3.5`)
- Removed duplicate manifest `ls-renderpearl.pw.toml` in `1.21.1` and `1.21.4` (duplicate of `renderpearl.pw.toml`, which caused Modrinth App import path collisions)

**Resource Pack Changes:**
- Unchanged

**Config Changes:**
- Added (`1.21.1`): `options.txt`, `config/iris.properties` (`shaderPack=Mellow Shader v1.5.1.zip`), and `config/zoomify.json` for parity with other versions
- Updated: `versions/1.21.11/config/iris.properties` (`shaderPack=Mellow v2.2.1.zip`)
- Updated: `versions/26.1/config/iris.properties` (`shaderPack=Mellow Shader v3.2.zip`)
- Updated: `versions/26.2/config/iris.properties` (`shaderPack=Mellow v3.4.1a.zip`)
- Updated (`26.3`): `versions/26.3/config/iris.properties` (`shaderPack=Mellow v3.5.zip`) and `versions/26.3/options.txt` (`version:5023`, `enableVsync:false`, `guiScale:3`, `textureFiltering:0`, `macFullscreenMenuVisibility:false`, `preferredGraphicsBackend:"default"`, `tutorialStep:none`)

---

## [1.2.4] - 2026-10-25

Update for Minecraft 26.3

**Minecraft Version**
- Version 26.3

**Fabric Support**
- Loader version 0.20.1

-----------------------

**Package Updates**

**Mods:**
- Updated: 3D Skin Layers
- Updated: Better Block Entities
- Updated: Capes
- Updated: Cloth Config API
- Updated: Elytra Contrails Mod
- Updated: Entity Culling
- Updated: [ETF] Entity Texture Features
- Updated: Fabric API
- Updated: Fabric Language Kotlin
- Updated: ImmediatelyFast
- Updated: Iris Shaders
- Updated: LambDynamicLights - Dynamic Lights
- Updated: Lithium
- Updated: MacOS Input Fixes
- Updated: Mod Menu
- Updated: More Culling
- Updated: Reese's Sodium Options
- Updated: Shulker Box Tooltip
- Updated: Simple HUD Enhanced
- Updated: Simple Voice Chat
- Updated: Sodium Extra
- Updated: Sodium
- Updated: YetAnotherConfigLib
- Updated: Zoomify

**Shaderpack Changes:**
- Updated: BSL Shaders (BSL_v10.1.8.zip)
- Updated: MakeUp - Ultra Fast (MakeUp-UltraFast-9.6.zip)
- Updated: Mellow (Mellow v3.4.1a.zip)

**Resource Pack Changes:**
- Updated: Translations for Sodium

---

## [1.2.3] - 2026-09-18

Update for Minecraft 26.2

**Package Updates**
- Updated: `versions/26.2/pack.toml` (version bump to 1.2.3)

---

## [1.2.2] - 2026-09-18

Update for Minecraft 26.2

**Minecraft Version**
- Version 26.2

**Fabric Support**
- Loader version 0.19.5

-----------------------

**Package Updates**

**Mods:**
- Updated: 3D Skin Layers
- Updated: Better Block Entities
- Updated: Capes
- Updated: Cloth Config API
- Updated: Elytra Contrails Mod
- Updated: Entity Culling
- Updated: [ETF] Entity Texture Features
- Updated: Fabric API
- Updated: Fabric Language Kotlin
- Updated: ImmediatelyFast
- Updated: Iris Shaders
- Updated: LambDynamicLights - Dynamic Lights
- Updated: Lithium
- Updated: MacOS Input Fixes
- Updated: Mod Menu
- Updated: More Culling
- Updated: Reese's Sodium Options
- Updated: Shulker Box Tooltip
- Updated: Simple HUD Enhanced
- Updated: Simple Voice Chat
- Updated: Sodium Extra
- Updated: Sodium
- Updated: YetAnotherConfigLib
- Updated: Zoomify

**Shaderpack Changes:**
- Updated: BSL Shaders
- Updated: Complementary Shaders - Reimagined
- Updated: Complementary Shaders - Unbound
- Updated: MakeUp - Ultra Fast
- Updated: Mellow
- Updated: Miniature Shader

**Resource Pack Changes:**
- Updated: Translations for Sodium

**Config Changes:**
- Updated: `iris.properties` (Default shader pack set to Mellow Shader v3.2)

---

## [1.2.1] - 2026-05-28

Patch 1.2.1 for Minecraft 26.1.2

Major change is an update to retiNO which improves FPS on Retina displays

**Minecraft Version**
- Version 26.1.2

**Fabric Support**
- Loader version 0.149.0+26.1.2

-----------------------

**Package Updates**

**Mods:**
- Updated: Fabric API (`fabric-api.pw.toml`)
- Updated: retiNO (`retino.pw.toml`)
- Updated: Sodium (`sodium.pw.toml`)

**Shaderpack Changes:**
- Updated: Complementary Reimagined (`shaderpacks/complementary-reimagined.pw.toml`)
- Updated: Complementary Unbound (`shaderpacks/complementary-unbound.pw.toml`)
- Updated: MakeUp - Ultra Fast (`shaderpacks/makeup-ultra-fast-shaders.pw.toml`)
- Updated: Mellow (`shaderpacks/mellow.pw.toml`)

**Resource Pack Changes:**
- Updated: Translations for Sodium (`translations-for-sodium.pw.toml`)

---

## [1.2.0] - 2026-05-17

Notable changes to this update for Minecraft 26.1 (Tiny Takeover)

**Minecraft Version**
- Version 26.1.2

**Fabric Support**
- Loader version 0.149.0+26.1.2

-----------------------

**Known Issues**
- Shader FPS can be low because retiNO is not working with 26.1.x to reduce high-density screen resolutions (aka retina displays).
- *Workaround*: Reduce your Display's screen resolution in System Settings.

-----------------------

**Package Updates**

**Mods:**
- Added: LambDynamicLights
- Added: Better Block Entities
- Added: Elytra Contrails Mod
- Updated (Major): Sodium
- Updated (Major): Lithium
- Updated (Major): Fabric API
- Updated (Major): Mod Menu
- Updated: 3D Skin Layers
- Updated: Iris Shaders
- Updated (Compatibility): Capes
- Updated (Compatibility): Cloth Config API
- Updated (Compatibility): Entity Culling
- Updated (Compatibility): Entity Texture Features
- Updated (Compatibility): Fabric Language Kotlin
- Updated (Compatibility): Ferrite Core
- Updated (Compatibility): Immediately Fast
- Updated (Compatibility): Clumps
- Updated (Compatibility): MacOS Input Fixes
- Updated (Compatibility): More Culling
- Updated (Compatibility): Reese's Sodium Options
- Updated (Compatibility): retiNO
- Updated (Compatibility): Shulker Box Tooltip
- Updated (Compatibility): Simple HUD Enhanced
- Updated (Compatibility): Simple Voice Chat
- Updated (Compatibility): Sodium Extras
- Updated (Compatibility): Yet Another Config Library
- Updated (Compatibility): Zoomify

**Shaderpack Changes:**
- Updated: BSL Shaders
- Updated: Complementary Reimagined
- Updated: Complementary Unbound
- Updated: MakeUp - Ultra Fast
- Updated: Mellow Shader
- Updated: Miniature Shader

**Resource Pack Changes:**
- Updated: Translations for Sodium

**Config Changes:**
- Updated: `options.txt`
- Removed: `config/dynamic_fps.json` (Legacy configuration removed)
- Tuned: `config/entityculling.json`
- Tuned: `config/iris.properties`
- Tuned: `config/simplehudenhanced.toml`
- Tuned: `config/zoomify.json`

---

## [1.1.7.1] - 2026-02-10

Notable changes to this update for Minecraft 1.21.11 (Mounts of Mayhem)

**Minecraft Version**
- Version 1.21.11

**Fabric Support**
- Loader version 0.18.4

-----------------------

**Package Updates**

**Mods:**
- Updated: Entity Culling
- Updated: Entity Texture Features
- Updated: Fabric API
- Updated: Fabric Language Kotlin
- Updated: Ferrite Core
- Updated: Immediately Fast
- Updated: Iris Shaders
- Updated: Lithium
- Updated: Mod Menu
- Updated: More Culling
- Updated: Reese's Sodium Options
- Updated: Shulker Box Tooltip
- Updated: Simple Voice Chat
- Updated: Sodium Extras
- Updated: Sodium
- Updated: Yet Another Config Library
- Updated: Zoomify

**Shaderpack Changes:**
- Added: Super Duper Vanilla
- Updated: BSL Shaders
- Updated: Complementary Reimagined
- Updated: Complementary Unbound
- Updated: MakeUp - Ultra Fast
- Updated: Mellow Shader
- Updated: Miniature Shader

**Resource Pack Changes:**
- Updated: Sodium Translations

---

## [1.1.7] - 2025-12-24

Notable changes to this update for Minecraft 1.21.11 (Mounts of Mayhem)

**Minecraft Version**
- Version 1.21.11

**Fabric Support**
- Loader version 0.18.2

-----------------------

**Package Updates**

**Mods:**
- Updated: 3dskinlayers
- Updated: Capes
- Updated: Cloth Config API
- Updated: Entity Culling
- Updated: Entity Texture Features
- Updated: Fabric API
- Updated: Ferrite Core
- Updated: Fabric Language Kotlin
- Updated: Immediately Fast
- Updated: Iris Shaders
- Updated: Lithium
- Updated: MacOS Input Fixes
- Updated: Mod Menu
- Updated: More Culling
- Updated: Reese's Sodium Options
- Updated: Shulker Box Tooltip
- Updated: Simple HUD Enhanced
- Updated: Simple Voice Chat
- Updated: Sodium Extras
- Updated: Sodium
- Updated: Yet Another Config Library
- Updated: Zoomify

**Shaderpack Changes:**
- Updated: BSL Shaders
- Updated: MakeUp - Ultra Fast
- Updated: Mellow Shader
- Updated: Miniature Shader

**Resource Pack Changes:**
- Updated: Sodium Translations

---

## [1.1.6] - 2025-10-16

Notable changes to this update for Minecraft 1.21.10 (The Copper Age)

**Minecraft Version**
- Version 1.21.10

**Fabric Support**
- Loader version 0.17.3

-----------------------

**Package Updates**

**Mod Configuration Changes:**
- MC Options Changes (`options.txt`):
  - FOV: 90
  - Max FPS: 120
  - Resource Packs: reordered

**Shader Configurations:**
- Iris: disabled update message

**Mods:**
- Updated: 3dskinlayers
- Updated: Capes
- Updated: Cloth Config
- Updated: Entity Culling
- Updated: Entity Texture Features
- Updated: Fabric API
- Updated: Immediately Fast
- Updated: Iris Shaders
- Updated: Lithium
- Updated: Ly Clumps
- Updated: macOS Inputs
- Updated: ModMenu
- Updated: More Culling
- Updated: Reese's Sodium Options
- Updated: Shulkerbox Tooltip
- Updated: Simple HUD Enhanced
- Updated: Simple Voice Chat
- Updated: Sodium Extras
- Updated: Sodium
- Updated: Yet Another Config Library
- Updated: Zoomify

**Shaderpack Changes:**
- Updated: Complementary Shaders - Reimagined
- Updated: Complementary Shaders - Unbound
- Updated: MakeUp UltraFast
- Updated: Mellow Shader

**Resource Pack Changes:**
- Updated: Sodium Translations

---

## [1.1.5] - 2025-09-21

Notable changes to this update for Minecraft 1.21.8 (Chase the Skies)

**Minecraft Version**
- Version 1.21.8

**Fabric Support**
- Loader version 0.17.2

-----------------------

**Package Updates**

**Mods:**
- Updated: 3dskinlayers
- Updated: Capes
- Updated: Entityculling
- Updated: Entitytexturefeatures
- Updated: Fabric API
- Updated: Fabric Language Kotlin
- Updated: Immediatelyfast
- Updated: Iris
- Updated: Ly Clumps
- Updated: ModMenu
- Updated: Simple HUD
- Removed: Rentina

**Shaderpack Changes:**
- Added: Miniature Shader
- Updated: MakeUp UltraFast
- Updated: Mellow Shader
- Removed: RenderPearl
- Removed: Shrimple

**Shader Configurations:**
- Removed old shader config files

---

## [1.1.4] - 2025-06-30

Notable changes to this update for Minecraft 1.21.6 (Chase the Skies)

**Minecraft Version**
- Version 1.21.6

**Fabric Support**
- Loader version 0.16.14

-----------------------

**Package Updates**

**Mods:**
- Removed: Clumps by jaredlll08
- Added: Clumps by lullaby (alternate XP orb clumping mod to reduce lag)

**Shaderpack Changes:**
- Updated: BSL Shaders
- Updated: MakeUp UltraFast
- Updated: Mellow Shader
- Updated: RenderPearl

---

## [1.1.3] - 2025-06-29

Notable changes to this update for Minecraft 1.21.5

- Added `options.txt` to the bundle to enable resource packs and other basic settings
- Enabled `Complementary Shaders - Reimagined` by default

**Minecraft Version**
- Version 1.21.5

**Fabric Support**
- Loader version 0.16.14

-----------------------

**Package Updates**

**Mods:**
- Removed: Memory Leak Fix (Deprecated)

**Mod Configuration Changes:**
- Added: `options.txt`

**Shaderpack Changes:**
- Updated: BSL Shaders
- Updated: Complementary Shaders - Reimagined
- Updated: Complementary Shaders - Unbound
- Updated: MakeUp UltraFast
- Updated: Mellow Shader
- Updated: RenderPearl

**Shader Configurations:**
- Updated: Iris

---

## [1.1.2] - 2024-12-23

Support for Minecraft version 1.21.4

**Minecraft Version**
- Version 1.21.4

**Fabric Support**
- Loader version 0.16.9

-----------------------

**Package Updates**

**Mods:**
- Added: Zoomify
- Removed: Indium (project deprecated)
- Removed: Dynamic FPS

**Mod Configurations:**
- Added: EntityCulling
- Added: Iris
- Added: Zoomify

**Shader Packs:**
- Added: ComplementaryUnbound

**Shader Configurations:**
- Added: BSL
- Added: ComplementaryUnbound
- Added: ComplementaryReimagined
- Added: Iris

---

## [1.1.1] - 2024-12-22

Support for Minecraft version 1.21 and 1.21.1

**Minecraft Version**
- Version 1.21.1
- Version 1.21

**Fabric Support**
- Loader version 0.15.11

-----------------------

**Package Updates**

**Mods:**
- Added: Entity Texture Features
- Added: Indium
- Removed: Emuno

**Shaderpacks:**
- Added: Render Pearl
- Removed: Builders QOL Shader

---

## [1.1.0] - 2024-04-30

Initializing a full project environment

- Shifted the project from building via the Modrinth app to using packwiz, allowing this modpack to be maintained and built deterministically across multiple Minecraft launchers.

---

## [1.0.0] - 2024-02-26

Initial release of the MacOS-Optimized modpack

- Initial release curated for Apple Silicon and macOS systems.
- Core Fabric optimization stack featuring Sodium, Lithium, Iris Shaders, and macOS input fixes.
