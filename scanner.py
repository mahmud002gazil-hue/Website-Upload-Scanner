import sys
from colorama import init, Fore
from modules.finder import UploadFinder
from modules.tester import UploadTester

# Renkli çıktılar için colorama'yı başlat
init()

def banner():
    print(Fore.CYAN + """
    ==================================================
    * PyUploadScanner - Web Vulnerability Tool   *
    ==================================================
    """ + Fore.RESET)

def main():
    banner()
    
    if len(sys.argv) < 2:
        print(f"{Fore.YELLOW}Kullanım: python scanner.py <hedef_url>{Fore.RESET}")
        print(f"Örnek: python scanner.py http://example.com")
        sys.exit(1)
        
    target = sys.argv[1]
    wordlist = "wordlist.txt" # Varsayılan wordlist
    
    # 1. Aşama: Sayfa Bulma
    finder = UploadFinder(target, wordlist)
    found_pages = finder.scan_paths()
    
    if not found_pages:
        print(f"{Fore.RED}[-] Hiçbir yükleme sayfası bulunamadı.{Fore.RESET}")
        return

    # 2. Aşama: Bulunan Sayfaları Test Etme
    for page in found_pages:
        tester = UploadTester(page)
        tester.test_bypass_methods()

if __name__ == "__main__":
    main()
