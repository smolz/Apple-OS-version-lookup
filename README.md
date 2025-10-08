# Apple OS Version Lookup Tool

A comprehensive Python script for looking up Apple operating system versions and their internal codenames from 1984 to 2026.

## Features

- **Complete Apple OS History**: From System 1.0 (1984) to the latest 2026 releases
- **Internal Codenames**: Includes Apple's secret development codenames for all platforms
- **All Apple Platforms**: macOS, iOS, iPadOS, watchOS, tvOS, visionOS, and audioOS
- **Multiple Search Options**: 
  - Look up all OS versions by year
  - Display complete chronological history
  - Browse individual platform histories
- **Interactive Menu System**: Easy-to-use command-line interface

## Supported Operating Systems

### macOS (1984-2026)
- **Classic Mac OS**: System 1.0 through Mac OS 9.0.4
- **Mac OS X/macOS**: 10.0 Cheetah through macOS 26 Tahoe
- **Codenames**: Includes both public names and internal codenames (wine names, California locations, etc.)

### iOS (2007-2026)
- **iPhone OS 1-3**: Early iPhone operating systems
- **iOS 4-18**: Modern iOS versions
- **iOS 26**: New year-based versioning (2025)
- **Codenames**: Ski resort themed internal names (Alpine, Big Bear, Kirkwood, etc.)

### iPadOS (2019-2026)
- **iPadOS 13-18**: iPad-specific operating system
- **iPadOS 26**: Year-based version (2025)
- **Codenames**: Shares codenames with iOS

### watchOS (2015-2026)
- **watchOS 1-11**: Apple Watch operating systems
- **watchOS 26**: Year-based version (2025)
- **Codenames**: Beach-themed names (Maui, Lanikai, Santorini, etc.)

### tvOS (2007-2026)
- **Apple TV 1st Gen**: Mac OS X-based software (1.0-3.0)
- **Apple TV iOS**: iOS-based versions (4.0-7.0)
- **Modern tvOS**: tvOS 9-18 and tvOS 26
- **Codenames**: Star Wars themes early on, then varied themes

### visionOS (2023-2026)
- **visionOS 1-2**: Apple Vision Pro operating system
- **visionOS 26**: Year-based version (2025)
- **Codenames**: Space/exploration themed (Borealis, Constellation, Discovery)

### audioOS (2018-2026)
- **audioOS 12-18**: HomePod operating system
- **audioOS 26**: Year-based version (2025)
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
Enter any year from 1984-2025 to see all Apple OS versions released that year.

**Example:**
```
Enter a year (1984-2025): 2007

OS versions released in 2007:
macOS:    Version  10.5 - Leopard (Chablis)
iOS:      Version   1.0 - iPhone OS 1 (Alpine)
iPadOS:   Version   N/A - Not released yet
watchOS:  Version   N/A - Not released yet
tvOS:     Version   1.0 - Apple TV 1st Gen Software 1.0 (Lobot)
visionOS: Version   N/A - Not released yet
audioOS:  Version   N/A - Not released yet
```

#### Option 2: Display all releases
Shows the complete chronological history of all Apple operating systems.

#### Option 3: Browse by platform
Select a specific platform to explore its complete version history or look up a specific year.

## Key Historical Notes

### Apple's Versioning Changes
- **2025**: Apple switched to year-based versioning (version 26) across all platforms
- **Classic to OS X**: Major transition from System software to Unix-based Mac OS X in 2001
- **iOS Birth**: iPhone OS 1.0 launched alongside the original iPhone in 2007
- **Platform Splits**: iPadOS split from iOS in 2019, tvOS became separate from iOS in 2015

### Codename Themes
- **macOS**: Wine names (Merlot, Cabernet) then California locations (Yosemite, Mojave)
- **iOS**: Ski resorts and mountains (Alpine, Telluride, Innsbruck)
- **watchOS**: Beaches and coastal locations (Maui, Santorini, Kauai)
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

## Changelog

### v1.1.0
- Major refactor for performance and maintainability.
- Added dynamic year ranges and data for 2026.

### v1.0.0
- Initial release.

For a detailed history of changes, please see the [CHANGELOG.md](CHANGELOG.md) file.

---

*Note: This tool is for informational and historical purposes. All trademarks and codenames are property of Apple Inc.*