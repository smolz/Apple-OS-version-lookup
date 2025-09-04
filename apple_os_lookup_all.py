#!/usr/bin/env python3

def get_os_versions(year):
    """
    Returns all Apple operating system versions released in the given year.
    """
    # Dictionary mapping years to OS versions with their internal codenames
    macos_versions = {
        1984: {"version": "System 1.0", "codename": "System Software"},
        1985: {"version": "System 2.0", "codename": "System Software"},
        1986: {"version": "System 3.0", "codename": "System Software"},
        1987: {"version": "System 4.0", "codename": "System Software"},
        1988: {"version": "System 6.0", "codename": "System Software"},
        1991: {"version": "System 7.0", "codename": "Blue / Big Bang"},
        1994: {"version": "System 7.5", "codename": "Mozart / Capone"},
        1997: {"version": "Mac OS 8", "codename": "Tempo"},
        1998: {"version": "Mac OS 8.5", "codename": "Allegro"},
        1999: {"version": "Mac OS 9", "codename": "Sonata"},
        2000: {"version": "Mac OS 9.0.4", "codename": "Fortissimo"},
        2001: {"version": "10.0", "codename": "Cheetah"},
        2002: {"version": "10.1", "codename": "Puma"},
        2003: {"version": "10.2", "codename": "Jaguar"},
        2004: {"version": "10.3", "codename": "Panther (Pinot)"},
        2005: {"version": "10.4", "codename": "Tiger (Merlot)"},
        2007: {"version": "10.5", "codename": "Leopard (Chablis)"},
        2009: {"version": "10.6", "codename": "Snow Leopard (Moscone)"},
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
    }
    
    ios_versions = {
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
    }
    
    ipados_versions = {
        2019: {"version": "13.0", "codename": "iPadOS 13 (Yukon)"},
        2020: {"version": "14.0", "codename": "iPadOS 14 (Azul)"},
        2021: {"version": "15.0", "codename": "iPadOS 15 (Sky)"},
        2022: {"version": "16.0", "codename": "iPadOS 16 (Sydney)"},
        2023: {"version": "17.0", "codename": "iPadOS 17 (Dawn)"},
        2024: {"version": "18.0", "codename": "iPadOS 18 (Crystal)"},
        2025: {"version": "26", "codename": "iPadOS 26 (Luck)"},
    }
    
    watchos_versions = {
        2015: {"version": "1.0", "codename": "watchOS 1 (PeacockSummer)"},
        2016: {"version": "2.0", "codename": "watchOS 2 (Fenway)"},
        2017: {"version": "3.0", "codename": "watchOS 3 (Kauai)"},
        2018: {"version": "4.0", "codename": "watchOS 4 (Maui)"},
        2019: {"version": "5.0", "codename": "watchOS 5 (Lanikai)"},
        2020: {"version": "6.0", "codename": "watchOS 6 (Kiholo)"},
        2021: {"version": "7.0", "codename": "watchOS 7 (Kaiwa)"},
        2022: {"version": "8.0", "codename": "watchOS 8 (Huntington)"},
        2023: {"version": "9.0", "codename": "watchOS 9 (Laguna)"},
        2024: {"version": "10.0/11.0", "codename": "watchOS 10 (Palawan) / watchOS 11 (Santorini)"},
        2025: {"version": "26", "codename": "watchOS 26"},
    }
    
    tvos_versions = {
        2007: {"version": "1.0", "codename": "Apple TV 1st Gen Software 1.0 (Lobot)"},
        2008: {"version": "2.0", "codename": "Apple TV 1st Gen Software 2.0 (Lobot)"},
        2009: {"version": "3.0", "codename": "Apple TV 1st Gen Software 3.0 (Lando)"},
        2010: {"version": "4.0", "codename": "Apple TV iOS 4.0 (Mojave)"},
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
        2025: {"version": "26", "codename": "tvOS 26 (Lotus)"},
    }
    
    visionos_versions = {
        2023: {"version": "1.0", "codename": "visionOS 1 (Borealis/Oak)"},
        2024: {"version": "2.0", "codename": "visionOS 2 (Constellation)"},
        2025: {"version": "26", "codename": "visionOS 26 (Discovery)"},
    }
    
    audioos_versions = {
        2018: {"version": "12.0", "codename": "audioOS 12 (Peace)"},
        2019: {"version": "13.0", "codename": "audioOS 13 (Yukon)"},
        2020: {"version": "14.0", "codename": "audioOS 14 (Archer)"},
        2021: {"version": "15.0", "codename": "audioOS 15 (Satellite)"},
        2022: {"version": "16.0", "codename": "audioOS 16 (Paris)"},
        2023: {"version": "17.0", "codename": "audioOS 17"},
        2024: {"version": "18.0", "codename": "audioOS 18"},
        2025: {"version": "26", "codename": "audioOS 26"},
    }
    
    result = {
        "macOS": macos_versions.get(year, {"version": "N/A", "codename": "No version released this year"}),
        "iOS": ios_versions.get(year, {"version": "N/A", "codename": "No version released this year"}),
        "iPadOS": ipados_versions.get(year, {"version": "N/A", "codename": "Not released yet" if year < 2019 else "No version released this year"}),
        "watchOS": watchos_versions.get(year, {"version": "N/A", "codename": "Not released yet" if year < 2015 else "No version released this year"}),
        "tvOS": tvos_versions.get(year, {"version": "N/A", "codename": "Not released yet" if year < 2007 else "No version released this year"}),
        "visionOS": visionos_versions.get(year, {"version": "N/A", "codename": "Not released yet" if year < 2023 else "No version released this year"}),
        "audioOS": audioos_versions.get(year, {"version": "N/A", "codename": "Not released yet" if year < 2018 else "No version released this year"}),
    }
    
    return result

def display_all_releases():
    """
    Displays all releases of all Apple operating systems chronologically.
    """
    print("\nAll Apple Operating System Releases (1984-2025):")
    print("=" * 70)
    
    # Years to check
    years = range(1984, 2026)
    
    # OS names for consistent ordering
    os_names = ["macOS", "iOS", "iPadOS", "watchOS", "tvOS", "visionOS", "audioOS"]
    
    # Track the last displayed content for each OS to avoid repetition
    last_displayed = {os_name: {"version": "", "codename": ""} for os_name in os_names}
    
    # Display releases by year
    for year in years:
        os_versions = get_os_versions(year)
        year_has_releases = False
        
        # Check if this year has any actual releases
        for os_name in os_names:
            if os_versions[os_name]["version"] != "N/A":
                if (os_versions[os_name]["version"] != last_displayed[os_name]["version"] or 
                    os_versions[os_name]["codename"] != last_displayed[os_name]["codename"]):
                    year_has_releases = True
                    break
        
        if year_has_releases:
            print(f"\n{year}:")
            print("-" * 80)
            
            for os_name in os_names:
                version_info = os_versions[os_name]
                
                # Only display if it's a real release (not N/A) and different from the last displayed
                if (version_info["version"] != "N/A" and 
                    (version_info["version"] != last_displayed[os_name]["version"] or 
                     version_info["codename"] != last_displayed[os_name]["codename"])):
                    print(f"{os_name:8} Version {version_info['version']:6} - {version_info['codename']}")
                    last_displayed[os_name] = version_info.copy()  # Make a copy to avoid reference issues

def display_platform_releases(platform):
    """
    Displays all releases for a specific platform chronologically.
    """
    platform_names = {
        "macOS": "macOS",
        "iOS": "iOS", 
        "iPadOS": "iPadOS",
        "watchOS": "watchOS",
        "tvOS": "tvOS",
        "visionOS": "visionOS",
        "audioOS": "audioOS"
    }
    
    print(f"\nAll {platform_names[platform]} Releases:")
    print("=" * 70)
    
    # Years to check
    years = range(1984, 2026)
    
    # Track the last displayed version to avoid repetition
    last_version = {"version": "", "codename": ""}
    
    # Display releases by year for this platform
    for year in years:
        os_versions = get_os_versions(year)
        version_info = os_versions[platform]
        
        # Only display if it's a real release (not N/A) and different from the last displayed
        if (version_info["version"] != "N/A" and 
            (version_info["version"] != last_version["version"] or 
             version_info["codename"] != last_version["codename"])):
            print(f"{year}: Version {version_info['version']:6} - {version_info['codename']}")
            last_version = version_info.copy()

def platform_menu():
    """
    Handles the platform-specific menu and options.
    """
    platforms = {
        "1": "macOS",
        "2": "iOS", 
        "3": "iPadOS",
        "4": "watchOS",
        "5": "tvOS",
        "6": "visionOS",
        "7": "audioOS"
    }
    
    while True:
        try:
            print("\nSelect a platform:")
            print("1. macOS")
            print("2. iOS")
            print("3. iPadOS") 
            print("4. watchOS")
            print("5. tvOS")
            print("6. visionOS")
            print("7. audioOS")
            print("b. Back to main menu")
            
            platform_choice = input("\nEnter your choice (1-7 or b): ")
            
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
                        year_input = input("\nEnter a year (1984-2025): ")
                        year = int(year_input)
                        
                        if year < 1984 or year > 2025:
                            print("Please enter a year between 1984 and 2025.")
                            continue
                            
                        os_versions = get_os_versions(year)
                        version_info = os_versions[selected_platform]
                        
                        print(f"\n{selected_platform} in {year}:")
                        print("-" * 50)
                        print(f"Version {version_info['version']:6} - {version_info['codename']}")
                    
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
                year_input = input("\nEnter a year (1984-2025): ")
                year = int(year_input)
                
                if year < 1984 or year > 2025:
                    print("Please enter a year between 1984 and 2025.")
                    continue
                    
                os_versions = get_os_versions(year)
                
                print(f"\nOS versions released in {year}:")
                print("-" * 80)
                
                print(f"macOS:    Version {os_versions['macOS']['version']:6} - {os_versions['macOS']['codename']}")
                print(f"iOS:      Version {os_versions['iOS']['version']:6} - {os_versions['iOS']['codename']}")
                print(f"iPadOS:   Version {os_versions['iPadOS']['version']:6} - {os_versions['iPadOS']['codename']}")
                print(f"watchOS:  Version {os_versions['watchOS']['version']:6} - {os_versions['watchOS']['codename']}")
                print(f"tvOS:     Version {os_versions['tvOS']['version']:6} - {os_versions['tvOS']['codename']}")
                print(f"visionOS: Version {os_versions['visionOS']['version']:6} - {os_versions['visionOS']['codename']}")
                print(f"audioOS:  Version {os_versions['audioOS']['version']:6} - {os_versions['audioOS']['codename']}")
            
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