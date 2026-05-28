import requests
from colorama import Fore

class UploadFinder:
    def __init__(self, target_url, wordlist_path):
        self.target_url = target_url if target_url.endswith('/') else target_url + '/'
        self.wordlist_path = wordlist_path

    def scan_paths(self):
        found_urls = []
        print(f"{Fore.BLUE}[*] Upload sayfaları taranıyor...{Fore.RESET}")
        
        try:
            with open(self.wordlist_path, 'r') as file:
                paths = [line.strip() for line in file if line.strip()]
        except FileNotFoundError:
            print(f"{Fore.RED}[-] Wordlist dosyası bulunamadı!{Fore.RESET}")
            return []

        for path in paths:
            url = self.target_url + path
            try:
                response = requests.get(url, timeout=5, allow_redirects=False)
                if response.status_code == 200:
                    print(f"{Fore.GREEN}[+] Sayfa Bulundu: {url} (Status: 200){Fore.RESET}")
                    found_urls.append(url)
            except requests.RequestException:
                continue
                
        return found_urls
