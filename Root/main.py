import os
import sys
from utils.logger import logger
from core.search import CommandSearcher

def main():
    # Inisialisasi searcher buat nyari di mapping.json
    searcher = CommandSearcher()
    
    logger.info("Udin Assistant v0.1-alpha is online!")
    print("Ketik 'exit' atau 'quit' buat udahan.")
    print("-" * 40)
    
    while True:
        try:
            # Ambil input user dengan gaya terminal
            current_dir = os.getcwd()
            user_input = input(f"Udin@{current_dir} > ").strip()
            
            if not user_input:
                continue

            if user_input.lower() in ['exit', 'quit', 'keluar', 'cabut']:
                logger.info("Oke bos, gue pamit dulu! 👋")
                break

            # STEP 1: Cek di mapping.json (Fuzzy Logic - Phase 2)
            match = searcher.find_match(user_input)
            
            if match:
                # Deteksi OS buat milih command yang pas
                # 'nt' itu Windows, selain itu kita anggap POSIX/Bash
                platform = "powershell" if os.name == 'nt' else "bash"
                cmd_to_run = match.get(platform)
                
                if cmd_to_run:
                    logger.success(f"Nemu nih! Maksud lo: '{match['description']}'")
                    print(f"Rencana eksekusi ({platform}): {cmd_to_run}")
                    # Nanti di Phase 4, fungsi executor.run(cmd_to_run) dipanggil di sini
                else:
                    logger.error(f"Command buat OS {platform} nggak ada di mapping.json lo!")
            
            else:
                # STEP 2: Kalau nggak nemu, lempar ke Llama (Phase 3)
                logger.info("Gak ada di mapping. Ini harusnya bagian Llama buat mikir...")
                print("Status: Menunggu integrasi core/brain.py")

        except KeyboardInterrupt:
            print("\n")
            logger.info("Main putus di tengah jalan? Oke, cabut!")
            break
        except Exception as e:
            logger.error(f"Ada error kocak: {e}")

if __name__ == "__main__":
    main()