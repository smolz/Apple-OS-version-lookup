# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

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
