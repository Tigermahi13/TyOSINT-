import os
import sys
import time
import urllib.request
import json
import hashlib

RED_BOLD = "\x1b[1;38;2;255;50;50m"
GREEN_BOLD = "\x1b[1;38;2;0;255;100m"
CYAN_BOLD = "\x1b[1;38;2;0;255;255m"
YELLOW_BOLD = "\x1b[1;38;2;255;255;0m"
RESET = "\x1b[0m"

def banner():
    os.system("clear")
    art = f"""{GREEN_BOLD}+==================================================+
|  _____ __   _______ ____   ___  _      |
| |_   _\\ \\ / /_   _|  _ \\ / _ \\| |     |
|   | |   \\ V /  | | | |_) | | | | |     |
|   | |    | |   | | |  _ <| |_| | |___  |
|   |_|    |_|   |_| |_| \\_\\___/|_____| |
|           [ ADVANCED OSINT SUITE ]       |
|        By Mahi Hacker | mahisec_13       |
+==================================================+{RESET}"""
    print(art)

def multi_platform_username_recon():
    print(YELLOW_BOLD + "\n[+] Multi-Platform Username Recon (Link Generator)" + RESET)
    username = input(GREEN_BOLD + "Enter target username: " + RESET)
    platforms = {
        "GitHub": f"https://github.com/{username}",
        "Instagram": f"https://www.instagram.com/{username}",
        "Twitter/X": f"https://twitter.com/{username}",
        "Facebook": f"https://www.facebook.com/{username}",
        "TikTok": f"https://www.tiktok.com/@{username}",
        "Pinterest": f"https://www.pinterest.com/{username}",
        "Reddit": f"https://www.reddit.com/user/{username}",
        "Telegram": f"https://t.me/{username}"
    }
    print(RED_BOLD + f"\n[+] Scanning all platforms for: {username}\n" + RESET)
    found_links = []
    for name, url in platforms.items():
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            urllib.request.urlopen(req)
            print(f"{GREEN_BOLD}[FOUND] {name} ---> {url}{RESET}")
            found_links.append(url)
        except Exception:
            print(f"{RED_BOLD}[NOT FOUND] {name}{RESET}")
    print(CYAN_BOLD + f"\n================== SUMMARY ==================" + RESET)
    print(f"Total Active Links Found: {len(found_links)}")
    if found_links:
        print(GREEN_BOLD + "Collected Links List:" + RESET)
        for link in found_links:
            print(f" - {link}")
    print(CYAN_BOLD + "=============================================" + RESET)
    input(RED_BOLD + "\nPress Enter to go back to main menu..." + RESET)

def email_lookup():
    print(YELLOW_BOLD + "\n[+] Email OSINT & Recon Module" + RESET)
    email = input(GREEN_BOLD + "Enter target email address: " + RESET).strip()
    if "@" not in email:
        print(RED_BOLD + "[-] Invalid email format!" + RESET)
        input(RED_BOLD + "\nPress Enter to go back..." + RESET)
        return
    print(RED_BOLD + f"\n[+] Analyzing email footprint for: {email}" + RESET)
    username, domain = email.split("@", 1)
    print(f"{GREEN_BOLD}[+] Extracted Username: {username}")
    print(f"[+] Extracted Domain: {domain}{RESET}")
    try:
        email_hash = hashlib.md5(email.lower().encode("utf-8")).hexdigest()
        gravatar_url = f"https://www.gravatar.com/{email_hash}.json"
        req = urllib.request.Request(gravatar_url, headers={"User-Agent": "Mozilla/5.0"})
        response = urllib.request.urlopen(req)
        data = json.loads(response.read().decode("utf-8"))
        print(RED_BOLD + "\n--- Gravatar Profile Found ---" + RESET)
        profile = data["entry"][0]
        print(f"Display Name: {profile.get('displayName', 'N/A')}")
        print(f"Profile URL: {profile.get('profileUrl', 'N/A')}")
    except Exception:
        print(f"{YELLOW_BOLD}[-] No public Gravatar profile found for this email.{RESET}")
    input(RED_BOLD + "\nPress Enter to go back to main menu..." + RESET)

def ip_lookup():
    print(YELLOW_BOLD + "\n[+] IP Geolocation Lookup" + RESET)
    ip = input(GREEN_BOLD + "Enter IP Address (leave blank for your own): " + RESET)
    try:
        url = f"http://ip-api.com/json/{ip}"
        response = urllib.request.urlopen(url)
        data = json.loads(response.read().decode("utf-8"))
        print(RED_BOLD + "\n--- Target Information ---" + RESET)
        print(f"IP: {data.get('query')}")
        print(f"Country: {data.get('country')}")
        print(f"Region: {data.get('regionName')}")
        print(f"City: {data.get('city')}")
        print(f"ISP: {data.get('isp')}")
    except Exception as e:
        print(RED_BOLD + f"[-] Error fetching data: {e}{RESET}")
    input(RED_BOLD + "\nPress Enter to go back to main menu..." + RESET)

def target_profiling():
    print(YELLOW_BOLD + "\n[+] Target Name & Public Footprint Recon" + RESET)
    name = input(GREEN_BOLD + "Enter target full name (e.g., John Doe): " + RESET)
    print(RED_BOLD + f"\n[+] Generating OSINT Search Dorks for: {name}" + RESET)
    print(GREEN_BOLD + f" 1. Name in quotes: \"{name}\"")
    print(f" 2. Professional profiles: \"{name}\" site:linkedin.com")
    print(f" 3. Social mentions: \"{name}\" site:facebook.com OR site:twitter.com" + RESET)
    input(RED_BOLD + "\nPress Enter to go back to main menu..." + RESET)

def system_info():
    print(YELLOW_BOLD + "\n[+] Fetching System Information..." + RESET)
    os.system("uname -a")
    os.system("termux-battery-status")
    input(RED_BOLD + "\nPress Enter to go back to main menu..." + RESET)

def main():
    while True:
        banner()
        print(GREEN_BOLD + "Welcome to TyTOOL Advanced OSINT Suite!" + RESET)
        print(RED_BOLD + "1. Multi-Platform Username Recon (Link List)" + RESET)
        print(RED_BOLD + "2. Email OSINT & Recon" + RESET)
        print(RED_BOLD + "3. IP Geolocation Lookup" + RESET)
        print(RED_BOLD + "4. Target Name & Footprint Search" + RESET)
        print(RED_BOLD + "5. View System & Battery Info" + RESET)
        print(RED_BOLD + "6. Exit" + RESET)
        choice = input(YELLOW_BOLD + "\nEnter your choice (1-6): " + RESET)
        if choice == "1":
            multi_platform_username_recon()
        elif choice == "2":
            email_lookup()
        elif choice == "3":
            ip_lookup()
        elif choice == "4":
            target_profiling()
        elif choice == "5":
            system_info()
        elif choice == "6":
            print(RED_BOLD + "\nExiting... Goodbye!" + RESET)
            sys.exit()
        else:
            print(RED_BOLD + "\n[-] Invalid option! Try again." + RESET)
            time.sleep(1)

if __name__ == "__main__":
    main()
