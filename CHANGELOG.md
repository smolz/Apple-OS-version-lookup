# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.6.0] - 2026-12-29
### Added
- **Web page**: every empty card in the year view now links somewhere useful: "Not released yet" goes to the platform's first release year, and "No release this year" goes to the year of its current release

## [2.5.0] - 2026-12-29
### Added
- **Web page**: "Discontinued" cards in the year view are now links; clicking one jumps to that platform's last release year (e.g. Classic Mac OS goes to 2001)

## [2.4.1] - 2026-12-29
### Changed
- Mac OS X Developer Previews 2-4 (Beaker, Bunsen, Gonzo) now note that they were part of a short-lived Muppets-themed series of internal build names

## [2.4.0] - 2026-12-29
### Added
- **Rhapsody / Mac OS X Server 1.x platform** (1997-2000): Developer Release 1 (Grail), Developer Release 2 (Titan), Mac OS X Server 1.0 (Hera) and 1.2 (Pele), with their build identifiers
- **Newton OS platform** (1993-1997): versions 1.0, 1.1, 1.3, 2.0 and 2.1. No OS codenames are publicly documented (only Newton hardware had them), so each entry says "No codename known"
- **Extra Classic Mac OS codenames** from Wikipedia: System 7.0 (M80, Pleiades), Mac OS 8.5 (Scimitar), Mac OS 9 (Gershwin, noted as listed by Wikipedia)
- CLI platform menu now lists all 10 platforms

### Changed
- **Web page**: expected (unreleased) entries are counted and worded separately ("7 expected releases on 7 platforms"), drawn as hollow dots on the timeline, and left out of the release total

## [2.3.0] - 2026-12-29
### Added
- **2027 (version 28) entries** for all current platforms, marked "expected" and unreleased. Reported codenames: iOS 28 / iPadOS 28 (Bell), macOS 28 (Poppy), per Bloomberg's Mark Gurman (May 2026). No codenames have been reported for watchOS, tvOS, visionOS or HomePod Software 28.
- **Apple TV Software 4.4** (2011, Telluride)
- **audioOS codenames** from The Apple Wiki: 17 (Starlight), 18 (Sapphire), 26 (Charisma), 27 (Lotus); added Dalaman (11.2.5, HomePod launch build) to audioOS 11

### Fixed
- **iPad 2010**: updated to iOS 4.2.1 (Jasper), not iOS 4.2 (Apex); Apex is iOS 4.0, which never ran on iPad
- **Apple TV Software 2.0**: removed "Lobot"; The Apple Wiki lists that codename for 1.0 only
- **Mac OS X 10.0**: removed "Cyan", which was the codename for the Mac OS X project as a whole
- **Classic Mac OS**: "System Software" was a product name, not a codename (System 1.0-5.0 now "No codename known"); System 6.0's listed codenames belong to the later 6.0.4-6.0.8 point releases and are now labelled that way

## [2.2.0] - 2026-12-29
### Added
- **Web front end**: `docs/index.html`, a self-contained static page (no server, no dependencies) with:
  - A timeline chart with one lane per platform; click or tap a year to open it
  - A year view showing each platform's release(s), or what was current, not yet released, or discontinued
  - A full release list with platform filters and search across versions and codenames
  - Shareable links to a year (`#year-2007`) and left/right arrow keys to step through years
- **`export_web.py`**: Builds `docs/index.html` from `web/template.html`, embedding `OS_DATA` from `apple_os_lookup_all.py` so the CLI data stays the single source of truth. Re-run it after any data change.

## [2.1.0] - 2026-12-12
### Changed
- **Version 27 releases confirmed**: All version 27 platforms shipped on September 14, 2026; entries updated from leaked to released data:
  - macOS 27 Golden Gate (Fizz; early codename Honeycrisp)
  - iOS 27 / iPadOS 27 (Rave; early codename Buttercup)
  - HomePod Software 27 (Apple's release name for audioOS 27)
- Added missing codenames: watchOS 26 (Nepali), tvOS 26 (Charisma)

### Fixed
- **watchOS release years**: watchOS 1 and 2 both shipped in 2015; every later release moved back one year (watchOS 3 in 2016 through watchOS 11 in 2024). watchOS 10 and 11 are no longer combined in 2024.
- **watchOS codenames 1–11**: Replaced unsourced names with the documented ones (SkiHill, Bondi, Daytona, Fortune, Glory, Grace, Hunter, Jupiter, Kincaid, Lighthouse, Moonstone)
- **Mac OS X release years**: 10.1 Puma moved to 2001 (alongside 10.0), 10.2 Jaguar to 2002, 10.3 Panther to 2003
- **Snow Leopard**: Removed unsourced "Moscone" codename
- **Classic Mac OS codenames**: 9.0.4 is Minuet; added 9.1 (Fortissimo, 2001); 9.2.2 is LU1 (Limelight Update 1)
- **audioOS 11**: Added HomePod's launch software (2018, Cinar/Emet/Fatsa/Gebze)

## [2.0.0] - 2025-10-10
### Added
- **Multiple releases per year support**: Implemented tuple-based keys `(year, sequence)` to handle years with multiple OS releases (e.g., Mac OS X Developer Previews in 1999-2000)
- **Classic Mac OS platform**: Separated Classic Mac OS (1984-2001) as a distinct platform from modern macOS
- **Mac OS X Developer Previews**: Added individual entries for Dev Preview 1, 2, 3, 4, and Public Beta (1999-2000) with their respective codenames (Beaker1N5, Beaker, Bunsen, Gonzo, Kodiak)
- **iPad history expansion**: Added iPad's iOS usage period (2010-2018) showing the iPad launched with iPhone OS 3.2 and used iOS until iPadOS split in 2019
- **Classic Mac OS completeness**: 
  - System 5.0 (1987) with MultiFinder
  - Mac OS 9.2.2 (2001) - the final Classic Mac OS release (Limelight)
  - Updated System 6.0 codenames (Antares/Big Deal/SixPack/Terminator)
- **Future OS versions**: Added version 27 (2026) entries for all platforms:
  - macOS 27 (Honeycrisp)
  - iOS 27 (Buttercup)
  - iPadOS 27 (Buttercup)
  - watchOS 27 (Orchid)
  - tvOS 27 (Lotus)
  - visionOS 27 (Eclipse)
  - audioOS 27
- **Enhanced platform browsing**: Expanded to 8 platforms (Classic Mac OS, macOS, iOS, iPadOS, watchOS, tvOS, visionOS, audioOS)

### Changed
- **Major architectural refactor**: Migrated from simple year-based dictionary keys to support both integer keys and tuple keys for multiple releases per year
- **Display logic improvements**: Each release now appears on its own line when multiple versions exist for a given year
- **Year range handling**: Updated `get_year_from_key()` and `sort_key_for_versions()` functions to properly handle both integer and tuple-based keys
- **README updates**: Comprehensive documentation updates reflecting the new architecture and expanded dataset

### Technical Notes
- The tuple key format `(year, sequence)` allows multiple entries per year while maintaining chronological ordering
- Display functions now iterate through sorted keys using custom `sort_key_for_versions()` for proper ordering
- Backward compatibility maintained for single-release years which continue to use integer keys

## [1.1.0] - 2025-10-08
### Added
- Data for the year 2026.
- `CHANGELOG.md` to track project history.

### Changed
- **Major Refactor**: Migrated all OS version data into a centralized `OS_DATA` constant to improve performance and maintainability.
- **Made year range fully dynamic.** The script now automatically determines the minimum and maximum supported years from the data, eliminating the need for manual code updates.
- **Improved Efficiency**: Rewrote display functions to iterate directly over the data, avoiding redundant calculations.
- **Reduced Repetition**: Simplified print logic in the main menu by using loops.
- Updated `README.md` to reflect the new dynamic year range and link to this changelog.

### Fixed
- Corrected the script filename in `README.md` usage examples.

## [1.0.0] - 2025-09-04
### Added
- **Initial Release**: A comprehensive Python script for looking up Apple operating system versions and their internal codenames from 1984 to 2025.
- Interactive command-line menu for browsing by year, viewing all releases, or exploring specific platforms.
- Complete dataset for macOS, iOS, iPadOS, watchOS, tvOS, visionOS, and audioOS.
- Includes internal Apple codenames for all versions.
