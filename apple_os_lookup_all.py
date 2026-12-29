#!/usr/bin/env python3

# Central data store for all OS versions
OS_DATA = {
    "Classic Mac OS": {
        "start_year": 1984,
        "versions": {
            1984: {"version": "System 1.0", "codename": "No codename known"},
            1985: {"version": "System 2.0", "codename": "No codename known"},
            1986: {"version": "System 3.0", "codename": "No codename known"},
            1987: {"version": "4.0 → 5.0", "codename": "No codename known (System 5 added MultiFinder)"},
            1988: {"version": "System 6.0", "codename": "No codename known (later 6.0.x: Antares, Big Deal, SixPack, Terminator)"},
            1991: {"version": "System 7.0", "codename": "Blue / Big Bang / M80 / Pleiades"},
            1994: {"version": "System 7.5", "codename": "Mozart / Capone"},
            1997: {"version": "Mac OS 8", "codename": "Tempo"},
            1998: {"version": "Mac OS 8.5", "codename": "Allegro / Scimitar"},
            1999: {"version": "Mac OS 9", "codename": "Sonata (Wikipedia also lists Gershwin)"},
            2000: {"version": "Mac OS 9.0.4", "codename": "Minuet"},
            (2001, 1): {"version": "Mac OS 9.1", "codename": "Fortissimo"},
            (2001, 2): {"version": "Mac OS 9.2.2", "codename": "LU1 / Limelight Update 1 (final Classic Mac OS release)"},
        }
    },
    "Rhapsody": {
        "start_year": 1997,
        "versions": {
            1997: {"version": "DR1", "codename": "Rhapsody Developer Release 1 (Grail; build Grail1Z4)"},
            1998: {"version": "DR2", "codename": "Rhapsody Developer Release 2 (Titan; build Titan1U)"},
            1999: {"version": "Server 1.0", "codename": "Mac OS X Server 1.0 (Hera; build Hera1O9)"},
            2000: {"version": "Server 1.2", "codename": "Mac OS X Server 1.2 (Pele; build Pele1Q10)"},
        }
    },
    "macOS": {
        "start_year": 1999,
        "versions": {
            (1999, 1): {"version": "Dev Preview 1", "codename": "Beaker1N5"},
            (1999, 2): {"version": "Dev Preview 2", "codename": "Beaker (Muppets-themed build name)"},
            (2000, 1): {"version": "Dev Preview 3", "codename": "Bunsen (Muppets-themed build name)"},
            (2000, 2): {"version": "Dev Preview 4", "codename": "Gonzo (Muppets-themed build name)"},
            (2000, 3): {"version": "Public Beta", "codename": "Kodiak"},
            (2001, 1): {"version": "10.0", "codename": "Cheetah"},
            (2001, 2): {"version": "10.1", "codename": "Puma"},
            2002: {"version": "10.2", "codename": "Jaguar"},
            2003: {"version": "10.3", "codename": "Panther (Pinot)"},
            2005: {"version": "10.4", "codename": "Tiger (Merlot)"},
            2007: {"version": "10.5", "codename": "Leopard (Chablis)"},
            2009: {"version": "10.6", "codename": "Snow Leopard"},
            2011: {"version": "10.7", "codename": "Lion (Barolo)"},
            2012: {"version": "10.8", "codename": "Mountain Lion (Zinfandel)"},
            2013: {"version": "10.9", "codename": "Mavericks (Cabernet)"},
            2014: {"version": "10.10", "codename": "Yosemite (Syrah)"},
            2015: {"version": "10.11", "codename": "El Capitan (Gala)"},
            2016: {"version": "10.12", "codename": "Sierra (Fuji)"},
            2017: {"version": "10.13", "codename": "High Sierra (Lobo)"},
            2018: {"version": "10.14", "codename": "Mojave (Liberty)"},
            2019: {"version": "10.15", "codename": "Catalina (Jazz)"},
            2020: {"version": "11", "codename": "Big Sur (GoldenGate)"},
            2021: {"version": "12", "codename": "Monterey (Star)"},
            2022: {"version": "13", "codename": "Ventura (Rome)"},
            2023: {"version": "14", "codename": "Sonoma (Sunburst)"},
            2024: {"version": "15", "codename": "Sequoia (Glow)"},
            2025: {"version": "26", "codename": "Tahoe (Cheer)"},
            2026: {"version": "27", "codename": "Golden Gate (Fizz; early codename Honeycrisp)"},
            2027: {"version": "28 (expected)", "codename": "macOS 28 (Poppy) - unreleased, expected fall 2027"},
        }
    },
    "Newton OS": {
        "start_year": 1993,
        "versions": {
            (1993, 1): {"version": "1.0", "codename": "No codename known (original MessagePad)"},
            (1993, 2): {"version": "1.1", "codename": "No codename known"},
            1994: {"version": "1.3", "codename": "No codename known"},
            1995: {"version": "2.0", "codename": "No codename known (first on MessagePad 120, December 1995)"},
            1997: {"version": "2.1", "codename": "No codename known (MessagePad 2000, eMate 300; final release)"},
        }
    },
    "iOS": {
        "start_year": 2007,
        "versions": {
            2007: {"version": "1.0", "codename": "iPhone OS 1 (Alpine)"},
            2008: {"version": "2.0", "codename": "iPhone OS 2 (Big Bear)"},
            2009: {"version": "3.0", "codename": "iPhone OS 3 (Kirkwood)"},
            2010: {"version": "4.0", "codename": "iOS 4 (Apex)"},
            2011: {"version": "5.0", "codename": "iOS 5 (Telluride)"},
            2012: {"version": "6.0", "codename": "iOS 6 (Sundance)"},
            2013: {"version": "7.0", "codename": "iOS 7 (Innsbruck)"},
            2014: {"version": "8.0", "codename": "iOS 8 (Okemo)"},
            2015: {"version": "9.0", "codename": "iOS 9 (Monarch)"},
            2016: {"version": "10.0", "codename": "iOS 10 (Whitetail)"},
            2017: {"version": "11.0", "codename": "iOS 11 (Tigris)"},
            2018: {"version": "12.0", "codename": "iOS 12 (Peace)"},
            2019: {"version": "13.0", "codename": "iOS 13 (Yukon)"},
            2020: {"version": "14.0", "codename": "iOS 14 (Azul)"},
            2021: {"version": "15.0", "codename": "iOS 15 (Sky)"},
            2022: {"version": "16.0", "codename": "iOS 16 (Sydney)"},
            2023: {"version": "17.0", "codename": "iOS 17 (Dawn)"},
            2024: {"version": "18.0", "codename": "iOS 18 (Crystal)"},
            2025: {"version": "26", "codename": "iOS 26 (Luck)"},
            2026: {"version": "27", "codename": "iOS 27 (Rave; early codename Buttercup)"},
            2027: {"version": "28 (expected)", "codename": "iOS 28 (Bell) - unreleased, expected fall 2027"},
        }
    },
    "iPadOS": {
        "start_year": 2010,
        "versions": {
            2010: {"version": "3.2 → 4.2.1", "codename": "iPad launched with iPhone OS 3.2 (Wildcat), updated to iOS 4.2.1 (Jasper)"},
            2011: {"version": "5.0", "codename": "iPad with iOS 5 (Telluride)"},
            2012: {"version": "6.0", "codename": "iPad with iOS 6 (Sundance)"},
            2013: {"version": "7.0", "codename": "iPad with iOS 7 (Innsbruck)"},
            2014: {"version": "8.0", "codename": "iPad with iOS 8 (Okemo)"},
            2015: {"version": "9.0", "codename": "iPad with iOS 9 (Monarch)"},
            2016: {"version": "10.0", "codename": "iPad with iOS 10 (Whitetail)"},
            2017: {"version": "11.0", "codename": "iPad with iOS 11 (Tigris)"},
            2018: {"version": "12.0", "codename": "iPad with iOS 12 (Peace)"},
            2019: {"version": "13.0", "codename": "iPadOS 13 (Yukon)"},
            2020: {"version": "14.0", "codename": "iPadOS 14 (Azul)"},
            2021: {"version": "15.0", "codename": "iPadOS 15 (Sky)"},
            2022: {"version": "16.0", "codename": "iPadOS 16 (Sydney)"},
            2023: {"version": "17.0", "codename": "iPadOS 17 (Dawn)"},
            2024: {"version": "18.0", "codename": "iPadOS 18 (Crystal)"},
            2025: {"version": "26", "codename": "iPadOS 26 (Luck)"},
            2026: {"version": "27", "codename": "iPadOS 27 (Rave; early codename Buttercup)"},
            2027: {"version": "28 (expected)", "codename": "iPadOS 28 (Bell) - unreleased, expected fall 2027"},
        }
    },
    "watchOS": {
        "start_year": 2015,
        "versions": {
            (2015, 1): {"version": "1.0", "codename": "watchOS 1 (SkiHill)"},
            (2015, 2): {"version": "2.0", "codename": "watchOS 2 (Bondi)"},
            2016: {"version": "3.0", "codename": "watchOS 3 (Daytona)"},
            2017: {"version": "4.0", "codename": "watchOS 4 (Fortune)"},
            2018: {"version": "5.0", "codename": "watchOS 5 (Glory)"},
            2019: {"version": "6.0", "codename": "watchOS 6 (Grace)"},
            2020: {"version": "7.0", "codename": "watchOS 7 (Hunter)"},
            2021: {"version": "8.0", "codename": "watchOS 8 (Jupiter)"},
            2022: {"version": "9.0", "codename": "watchOS 9 (Kincaid)"},
            2023: {"version": "10.0", "codename": "watchOS 10 (Lighthouse)"},
            2024: {"version": "11.0", "codename": "watchOS 11 (Moonstone)"},
            2025: {"version": "26", "codename": "watchOS 26 (Nepali)"},
            2026: {"version": "27", "codename": "watchOS 27 (Orchid)"},
            2027: {"version": "28 (expected)", "codename": "watchOS 28 - unreleased; codename not yet reported"},
        }
    },
    "tvOS": {
        "start_year": 2007,
        "versions": {
            2007: {"version": "1.0", "codename": "Apple TV 1st Gen Software 1.0 (Lobot)"},
            2008: {"version": "2.0", "codename": "Apple TV 1st Gen Software 2.0 (no codename known)"},
            2009: {"version": "3.0", "codename": "Apple TV 1st Gen Software 3.0 (Lando)"},
            2010: {"version": "4.0", "codename": "Apple TV iOS 4.0 (Mojave)"},
            2011: {"version": "4.4", "codename": "Apple TV iOS 4.4 (Telluride)"},
            2012: {"version": "5.0", "codename": "Apple TV iOS 5.0 (Hoodoo)"},
            2013: {"version": "6.0", "codename": "Apple TV iOS 6.0 (Innsbruck)"},
            2014: {"version": "7.0", "codename": "Apple TV iOS 7.0 (Okemo)"},
            2015: {"version": "9.0", "codename": "tvOS 9 (MonarchTide)"},
            2016: {"version": "10.0", "codename": "tvOS 10 (Union)"},
            2017: {"version": "11.0", "codename": "tvOS 11 (Topaz)"},
            2018: {"version": "12.0", "codename": "tvOS 12 (Hope)"},
            2019: {"version": "13.0", "codename": "tvOS 13 (Yager)"},
            2020: {"version": "14.0", "codename": "tvOS 14 (Archer)"},
            2021: {"version": "15.0", "codename": "tvOS 15 (Satellite)"},
            2022: {"version": "16.0", "codename": "tvOS 16 (Paris)"},
            2023: {"version": "17.0", "codename": "tvOS 17 (Starlight)"},
            2024: {"version": "18.0", "codename": "tvOS 18 (Sapphire)"},
            2025: {"version": "26", "codename": "tvOS 26 (Charisma)"},
            2026: {"version": "27", "codename": "tvOS 27 (Lotus)"},
            2027: {"version": "28 (expected)", "codename": "tvOS 28 - unreleased; codename not yet reported"},
        }
    },
    "visionOS": {
        "start_year": 2023,
        "versions": {
            2023: {"version": "1.0", "codename": "visionOS 1 (Borealis/Oak)"},
            2024: {"version": "2.0", "codename": "visionOS 2 (Constellation)"},
            2025: {"version": "26", "codename": "visionOS 26 (Discovery)"},
            2026: {"version": "27", "codename": "visionOS 27 (Eclipse)"},
            2027: {"version": "28 (expected)", "codename": "visionOS 28 - unreleased; codename not yet reported"},
        }
    },
    "audioOS": {
        "start_year": 2018,
        "versions": {
            (2018, 1): {"version": "11", "codename": "audioOS 11 (Cinar/Dalaman/Emet/Fatsa/Gebze)"},
            (2018, 2): {"version": "12.0", "codename": "audioOS 12 (Peace)"},
            2019: {"version": "13.0", "codename": "audioOS 13 (Yukon)"},
            2020: {"version": "14.0", "codename": "audioOS 14 (Archer)"},
            2021: {"version": "15.0", "codename": "audioOS 15 (Satellite)"},
            2022: {"version": "16.0", "codename": "audioOS 16 (Paris)"},
            2023: {"version": "17.0", "codename": "audioOS 17 (Starlight)"},
            2024: {"version": "18.0", "codename": "audioOS 18 (Sapphire)"},
            2025: {"version": "26", "codename": "audioOS 26 (Charisma)"},
            2026: {"version": "27", "codename": "HomePod Software 27 (Lotus)"},
            2027: {"version": "28 (expected)", "codename": "HomePod Software 28 - unreleased; codename not yet reported"},
        }
    }
}

# Dynamically determine the year range from the data
# Handle both int keys and tuple keys (year, sequence)
def get_year_from_key(key):
    return key[0] if isinstance(key, tuple) else key

def sort_key_for_versions(key):
    """Create a sortable key that handles both int and tuple keys"""
    if isinstance(key, tuple):
        return key  # (year, sequence)
    else:
        return (key, 0)  # Convert int year to (year, 0) for sorting

MIN_YEAR = min(data['start_year'] for data in OS_DATA.values())
MAX_YEAR = max(get_year_from_key(key) for data in OS_DATA.values() for key in data['versions'].keys() if data['versions'])


def get_os_versions(year):
    """
    Returns all Apple operating system versions released in the given year.
    Returns a dict where each OS maps to a list of version entries for that year.
    """
    result = {}
    for os_name, data in OS_DATA.items():
        # Find all entries for this year (handle both int keys and tuple keys)
        entries = []
        for key in sorted(data["versions"].keys(), key=sort_key_for_versions):
            key_year = get_year_from_key(key)
            if key_year == year:
                entries.append(data["versions"][key])
        
        if entries:
            result[os_name] = entries
        else:
            default_message = "Not released yet" if year < data["start_year"] else "No version released this year"
            result[os_name] = [{"version": "N/A", "codename": default_message}]
    return result

def display_all_releases():
    """
    Displays all releases of all Apple operating systems chronologically.
    """
    print(f"\nAll Apple Operating System Releases ({MIN_YEAR}-{MAX_YEAR}):")
    print("=" * 70)
    
    # Years to check
    years = range(MIN_YEAR, MAX_YEAR + 1)
    
    # OS names for consistent ordering
    os_names = list(OS_DATA.keys())
    
    # Track the last displayed content for each OS to avoid repetition
    last_displayed = {os_name: {"version": "", "codename": ""} for os_name in os_names}
    
    # Display releases by year
    for year in years:
        os_versions = get_os_versions(year)
        year_has_releases = False
        
        # Check if this year has any actual releases
        for os_name in os_names:
            for version_info in os_versions[os_name]:
                if version_info["version"] != "N/A":
                    if (version_info["version"] != last_displayed[os_name]["version"] or 
                        version_info["codename"] != last_displayed[os_name]["codename"]):
                        year_has_releases = True
                        break
            if year_has_releases:
                break
        
        if year_has_releases:
            print(f"\n{year}:")
            print("-" * 80)
            
            for os_name in os_names:
                for version_info in os_versions[os_name]:
                    # Only display if it's a real release (not N/A) and different from the last displayed
                    if (version_info["version"] != "N/A" and 
                        (version_info["version"] != last_displayed[os_name]["version"] or 
                         version_info["codename"] != last_displayed[os_name]["codename"])):
                        # Skip "Version" prefix for entries that already contain descriptive text
                        if "Dev Preview" in version_info["version"] or "Public Beta" in version_info["version"]:
                            print(f"{os_name:<16} {version_info['version']:<23} - {version_info['codename']}")
                        else:
                            print(f"{os_name:<16} Version {version_info['version']:<15} - {version_info['codename']}")
                        last_displayed[os_name] = version_info.copy()  # Make a copy to avoid reference issues

def display_platform_releases(platform):
    """
    Displays all releases for a specific platform chronologically.
    """
    print(f"\nAll {platform} Releases:")
    print("=" * 70)
    
    platform_data = OS_DATA[platform]["versions"]
    # Iterate through the sorted keys (handles both int and tuple keys with custom sort)
    for key in sorted(platform_data.keys(), key=sort_key_for_versions):
        version_info = platform_data[key]
        year = get_year_from_key(key)
        
        # Skip "Version" prefix for entries that already contain descriptive text
        if "Dev Preview" in version_info["version"] or "Public Beta" in version_info["version"]:
            print(f"{year}: {version_info['version']:<31} - {version_info['codename']}")
        else:
            print(f"{year}: Version {version_info['version']:<15} - {version_info['codename']}")

def platform_menu():
    """
    Handles the platform-specific menu and options.
    """
    platforms = {
        "1": "Classic Mac OS",
        "2": "Rhapsody",
        "3": "macOS",
        "4": "Newton OS",
        "5": "iOS",
        "6": "iPadOS",
        "7": "watchOS",
        "8": "tvOS",
        "9": "visionOS",
        "10": "audioOS"
    }
    
    while True:
        try:
            print("\nSelect a platform:")
            print("1. Classic Mac OS")
            print("2. Rhapsody")
            print("3. macOS")
            print("4. Newton OS")
            print("5. iOS")
            print("6. iPadOS")
            print("7. watchOS")
            print("8. tvOS")
            print("9. visionOS")
            print("10. audioOS")
            print("b. Back to main menu")
            
            platform_choice = input("\nEnter your choice (1-10 or b): ")
            
            if platform_choice.lower() == 'b':
                break
            
            if platform_choice not in platforms:
                print("Invalid choice. Please try again.")
                continue
                
            selected_platform = platforms[platform_choice]
            
            # Platform submenu
            while True:
                try:
                    print(f"\n{selected_platform} Options:")
                    print("1. Display all releases")
                    print("2. Look up by year")
                    print("b. Back to platform selection")
                    
                    sub_choice = input("\nEnter your choice (1, 2, or b): ")
                    
                    if sub_choice.lower() == 'b':
                        break
                    
                    elif sub_choice == '1':
                        display_platform_releases(selected_platform)
                    
                    elif sub_choice == '2':
                        year_input = input(f"\nEnter a year ({MIN_YEAR}-{MAX_YEAR}): ")
                        year = int(year_input)
                        
                        if not (MIN_YEAR <= year <= MAX_YEAR):
                            print(f"Please enter a year between {MIN_YEAR} and {MAX_YEAR}.")
                            continue
                            
                        os_versions = get_os_versions(year)
                        version_entries = os_versions[selected_platform]
                        
                        print(f"\n{selected_platform} in {year}:")
                        print("-" * 50)
                        for version_info in version_entries:
                            # Skip "Version" prefix for entries that already contain descriptive text
                            if "Dev Preview" in version_info["version"] or "Public Beta" in version_info["version"]:
                                print(f"{version_info['version']:<31} - {version_info['codename']}")
                            else:
                                print(f"Version {version_info['version']:<15} - {version_info['codename']}")
                    
                    else:
                        print("Invalid choice. Please try again.")
                        
                except ValueError:
                    print("Please enter a valid number.")
                    
        except KeyboardInterrupt:
            print("\nReturning to main menu...")
            break

def main():
    print("Apple OS Version Lookup Tool")
    print("===========================")
    print("Now includes internal Apple codenames!")
    
    while True:
        try:
            print("\nOptions:")
            print("1. Look up by year")
            print("2. Display all releases")
            print("3. Browse by platform")
            print("q. Quit")
            choice = input("\nEnter your choice (1, 2, 3, or q): ")
            
            if choice.lower() == 'q':
                print("Goodbye!")
                break
            
            elif choice == '1':
                year_input = input(f"\nEnter a year ({MIN_YEAR}-{MAX_YEAR}): ")
                year = int(year_input)
                
                if not (MIN_YEAR <= year <= MAX_YEAR):
                    print(f"Please enter a year between {MIN_YEAR} and {MAX_YEAR}.")
                    continue
                    
                os_versions = get_os_versions(year)
                
                print(f"\nOS versions released in {year}:")
                print("-" * 80)
                for os_name, version_entries in os_versions.items():
                    for version_info in version_entries:
                        # Skip "Version" prefix for entries that already contain descriptive text
                        if "Dev Preview" in version_info["version"] or "Public Beta" in version_info["version"]:
                            print(f"{os_name:<16} {version_info['version']:<23} - {version_info['codename']}")
                        else:
                            print(f"{os_name:<16} Version {version_info['version']:<15} - {version_info['codename']}")
            
            elif choice == '2':
                display_all_releases()
            
            elif choice == '3':
                platform_menu()
                
            else:
                print("Invalid choice. Please try again.")
                
        except ValueError:
            print("Please enter a valid number.")
        except KeyboardInterrupt:
            print("\nProgram terminated.")
            break

if __name__ == "__main__":
    main()