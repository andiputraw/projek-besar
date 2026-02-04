import sys
import time
import random

class Foo:
    def main():
        pass

class Bar:
    def __init__(self):
        pass


   def main():
        pass



def intro():
    GREEN = "\033[92m"
    RESET = "\033[0m"
    
     lines = [
        "> INITIALIZING SECURE UPLINK...",
        "> ACCESSING ENCRYPTED NODE [192.168.1.254]...",
        "> LOADING HASH TABLES...",
        "> AUTHENTICATION SUCCESSFUL: ACCESS GRANTED.",
        "> SYSTEM READY FOR RESONANSI FREQUENCY SYNC.",
        "----------------------------------------------"
    ]
    
     for line in lines:
        for char in line:
            sys.stdout.write(f"{GREEN}{char}{RESET}")
            sys.stdout.flush()
            time.sleep(0.03) # Efek mengetik cepat
        print()
        time.sleep(0.3)
     print("\n")

def bar():
    # ANSI Color Codes
    GREEN = "\033[92m"
    BOLD = "\033[1m"
    RESET = "\033[0m"

     intro()
    

    tasks = [
        "Analyzing packet structure...",
        "Calibrating resonansi filters...",
        "Overriding system inhibitors...",
        "Establishing frequency bridge...",
        "Injecting core algorithm...",
        "Mapping neural pathways...",
        "Finalizing wave stabilization..."
    ]

    # ASCII Art untuk penutup: RESONANSI SIAP DIGAUNGKAN
    RESONANSI_ART = f"""{GREEN}{BOLD}
 ██████╗ ███████╗███████╗ ██████╗ ███╗   ██╗ █████╗ ███╗   ██╗███████╗██╗
 ██╔══██╗██╔════╝██╔════╝██╔═══██╗████╗  ██║██╔══██╗████╗  ██║██╔════╝██║
 ██████╔╝█████╗  ███████╗██║   ██║██╔██╗ ██║███████║██╔██╗ ██║███████╗██║
 ██╔══██╗██╔══╝  ╚════██║██║   ██║██║╚██╗██║██╔══██║██║╚██╗██║╚════██║██║
 ██║  ██║███████╗███████║╚██████╔╝██║ ╚████║██║  ██║██║ ╚████║███████║██║
 ╚═╝  ╚═╝╚══════╝╚══════╝ ╚═════╝ ╚═╝  ╚═══╝╚═╝  ╚═╝╚═╝  ╚═══╝╚══════╝╚═╝

 ███████╗██╗ █████╗ ██████╗     ██████╗ ██╗ ██████╗  █████╗ ██╗   ██╗███╗   ██╗ ██████╗ ██╗  ██╗ █████╗ ███╗   ██╗
 ██╔════╝██║██╔══██╗██╔══██╗    ██╔══██╗██║██╔════╝ ██╔══██╗██║   ██║████╗  ██║██╔════╝ ██║ ██╔╝██╔══██╗████╗  ██║
 ███████╗██║███████║██████╔╝    ██║  ██║██║██║  ███╗███████║██║   ██║██╔██╗ ██║██║  ███╗█████╔╝ ███████║██╔██╗ ██║
 ╚════██║██║██╔══██║██╔═══╝     ██║  ██║██║██║   ██║██╔══██║██║   ██║██║╚██╗██║██║   ██║██╔═██╗ ██╔══██║██║╚██╗██║
 ███████║██║██║  ██║██║         ██████╔╝██║╚██████╔╝██║  ██║╚██████╔╝██║ ╚████║╚██████╔╝██║  ██╗██║  ██║██║ ╚████║
 ╚══════╝╚═╝╚═╝  ╚═╝╚═╝         ╚═════╝ ╚═╝ ╚═════╝ ╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═══╝ ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝
{RESET}"""

     print(f"{GREEN}{BOLD}=== SYSTEM RESONANSI INITIALIZATION ==={RESET}")
    
    total_steps = 100 
     for i in range(total_steps + 1):
        percent = i
        
        # Buat progress bar [████░░░░]
        bar_length = 40
        filled_length = int(bar_length * i // total_steps)
        bar = '█' * filled_length + ' ' * (bar_length - filled_length)
        
        # Pilih pesan acak berdasarkan progress
        current_task = tasks[(i // 15) % len(tasks)]

        # Output ke terminal
        sys.stdout.write(f"\r{GREEN}PROSES: [{bar}] {percent}% | {current_task}{RESET}")
        sys.stdout.flush()
        
        # Delay acak
        if i == 99:
            time.sleep(2.0)
        elif i % 10 == 0:
            time.sleep(random.uniform(0.3, 0.6))
        else:
            time.sleep(random.uniform(0.02, 0.15))

    # Tampilkan ASCII Art yang sudah diperbaiki
    print("\n")
    print(RESONANSI_ART)

if __name__ == "__main__":
    try:
        # Menyembunyikan kursor
        sys.stdout.write("\033[?25l") 
        sys.stdout.flush()
        
        bar()
        
     except KeyboardInterrupt:
        print("\n\n\033[91m[!] PROSES DIHENTIKAN OLEH USER.\033[0m")
    finally:
        # Mengembalikan kursor
        sys.stdout.write("\033[?25h")
        sys.stdout.flush()

         