# Apple OS Version Lookup Tool

A comprehensive Python script for looking up Apple operating system versions and their internal codenames from 1984 to 2026.

## Features

- **Complete Apple OS History**: From System 1.0 (1984) to the latest 2026 releases, plus the expected 2027 (version 28) releases and their reported codenames
- **Internal Codenames**: Includes Apple's secret development codenames for all platforms
- **All Apple Platforms**: Classic Mac OS, Rhapsody (Mac OS X Server 1.x), macOS, Newton OS, iOS, iPadOS, watchOS, tvOS, visionOS, and audioOS
- **Multiple Releases Per Year**: Support for years with multiple OS releases (e.g., Mac OS X Developer Previews)
- **Platform History Split**: Classic Mac OS (1984-2001) and modern macOS (1999-present) tracked separately
- **Multiple Search Options**: 
  - Look up all OS versions by year
  - Display complete chronological history
  - Browse individual platform histories
- **Interactive Menu System**: Easy-to-use command-line interface

## Supported Operating Systems

### Classic Mac OS (1984-2001)
- **System Software**: System 1.0 through System 7.5
- **Mac OS 8-9**: Mac OS 8, 8.5, 9, 9.0.4, 9.1, and 9.2.2 (final release)
- **Codenames**: Blue, Mozart, Tempo, Allegro, Sonata, Minuet, Fortissimo, LU1, and more

### Rhapsody / Mac OS X Server 1.x (1997-2000)
- **Rhapsody Developer Releases 1-2** (1997-1998) and **Mac OS X Server 1.0 and 1.2** (1999-2000), the NeXT-based bridge to Mac OS X
- **Codenames**: Grail, Titan, Hera, Pele, with build identifiers such as Hera1O9

### macOS (1999-2027)
- **Developer Previews**: Mac OS X Dev Preview 1-4 and Public Beta (1999-2000)
- **Mac OS X 10.0-10.15**: Cheetah through Catalina
- **macOS 11-15**: Big Sur through Sequoia
- **macOS 26-28**: Year-based versioning (Tahoe, Golden Gate, and macOS 28 expected in 2027)
- **Codenames**: Includes both public names (California locations) and internal codenames (wine names, apple varieties)

### Newton OS (1993-1997)
- **Newton OS 1.0-2.1**: The MessagePad and eMate 300 operating system, from the original MessagePad to the final 2.1 release
- **Codenames**: None publicly documented for the OS itself (Newton hardware had codenames, such as Gelato for the MessagePad 120)

### iOS (2007-2027)
- **iPhone OS 1-3**: Early iPhone operating systems
- **iOS 4-18**: Modern iOS versions
- **iOS 26**: New year-based versioning (2025)
- **Codenames**: Ski resort themed internal names (Alpine, Big Bear, Kirkwood, etc.)

### iPadOS (2010-2027)
- **iPad with iOS**: iPhone OS 3.2 through iOS 12 (2010-2018)
- **iPadOS 13-18**: iPad-specific operating system (2019-2024)
- **iPadOS 26-27**: Year-based versioning (2025-2026)
- **Codenames**: Shares codenames with iOS

### watchOS (2015-2027)
- **watchOS 1-11**: Apple Watch operating systems
- **watchOS 26-27**: Year-based versioning (2025-2026)
- **Codenames**: SkiHill, Bondi, Daytona, Fortune, Glory ... Moonstone, Nepali, Orchid

### tvOS (2007-2027)
- **Apple TV 1st Gen**: Mac OS X-based software (1.0-3.0)
- **Apple TV iOS**: iOS-based versions (4.0-7.0)
- **Modern tvOS**: tvOS 9-18 and tvOS 26-27
- **Codenames**: Star Wars themes early on, then varied themes

### visionOS (2023-2027)
- **visionOS 1-2**: Apple Vision Pro operating system
- **visionOS 26-27**: Year-based versioning (2025-2026)
- **Codenames**: Space/exploration themed (Borealis, Constellation, Discovery, Eclipse)

### audioOS (2018-2027)
- **audioOS 11-18**: HomePod operating system
- **audioOS 26-27**: Year-based versioning (2025-2026); Apple calls the 27 release "HomePod Software 27"
- **Codenames**: Shares naming with other platforms

## Installation & Usage

### Requirements
- Python 3.6 or higher
- No external dependencies required

### Running the Script

```bash
python apple_os_lookup_all.py
```

### Menu Options

```
Apple OS Version Lookup Tool
===========================
Now includes internal Apple codenames!

Options:
1. Look up by year
2. Display all releases  
3. Browse by platform
q. Quit
```

#### Option 1: Look up by year
Enter any year from 1984-2027 to see all Apple OS versions released that year.

**Example:**
```
Enter a year (1984-2027): 2007

OS versions released in 2007:
--------------------------------------------------------------------------------
Classic Mac OS   Version N/A             - No version released this year
macOS            Version 10.5            - Leopard (Chablis)
iOS              Version 1.0             - iPhone OS 1 (Alpine)
iPadOS           Version N/A             - Not released yet
watchOS          Version N/A             - Not released yet
tvOS             Version 1.0             - Apple TV 1st Gen Software 1.0 (Lobot)
visionOS         Version N/A             - Not released yet
audioOS          Version N/A             - Not released yet
```

#### Option 2: Display all releases
Shows the complete chronological history of all Apple operating systems.

#### Option 3: Browse by platform
Select a specific platform to explore its complete version history or look up a specific year.

### Web Front End

`docs/index.html` is a self-contained web page built from the same `OS_DATA` as the command-line tool. It needs no server and no installs: open it in any browser, or serve the `docs/` folder with GitHub Pages.

The page has:
- A timeline with one lane per platform; click or tap a year to open it
- A year view showing each platform's release(s), or what was current, not yet released, or discontinued; click a platform without a release that year to jump to its first, current, or last release year
- A full release list with platform filters and search across versions and codenames
- Links to a specific year (for example `index.html#year-2007`) and left/right arrow keys to step through years

After changing any data in `apple_os_lookup_all.py`, rebuild the page:

```bash
python3 export_web.py
```

The page layout lives in `web/template.html`; `export_web.py` fills in the data, the project version (from `CHANGELOG.md`) and the build date.

## Key Historical Notes

### Apple's Versioning Changes
- **2025**: Apple switched to year-based versioning (version 26) across all platforms
- **Classic to OS X**: Major transition from System software to Unix-based Mac OS X in 2001
- **iOS Birth**: iPhone OS 1.0 launched alongside the original iPhone in 2007
- **Platform Splits**: iPadOS split from iOS in 2019, tvOS became separate from iOS in 2015

### Codename Themes
- **macOS**: Internal codenames were big cats (10.0-10.2), then wines (Pinot, Merlot, Cabernet) through 10.10, then apple varieties (Gala, Fuji, Lobo) and assorted names; public names went from big cats to California landmarks (Yosemite, Mojave, Golden Gate)
- **iOS**: Ski resorts and mountains (Alpine, Telluride, Innsbruck)
- **watchOS**: Mixed names (SkiHill, Bondi, Daytona, Moonstone, Orchid)
- **tvOS**: Mixed themes including Star Wars references (Lobot, Lando) and various others
- **visionOS**: Space and exploration themes (Borealis, Constellation, Discovery)

## Data Sources

Version information and codenames compiled from:
- Apple's official release documentation
- The Apple Wiki (theapplewiki.com)
- Wikipedia's Apple operating system articles
- Historical Apple press releases and developer documentation

## Contributing

Contributions are welcome! Please feel free to submit pull requests for:
- Missing version information
- Additional codenames
- Bug fixes
- Feature improvements

## License

This project is licensed under the GNU Affero General Public License v3.0 (AGPL-3.0). See the LICENSE file for details.

This copyleft license ensures that any modifications or improvements to this tool remain open source and benefit the entire community, even when used in web services or SaaS applications.

## Version History

For a detailed history of all changes, updates, and releases, please see the [CHANGELOG.md](CHANGELOG.md) file.

---

*Note: This tool is for informational and historical purposes. All trademarks and codenames are property of Apple Inc.*