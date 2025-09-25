import argparse
from utils import get_valid_subnet
from utils import get_valid_subnet_from_input


def print_banner():
    banner = r"""
 /$$   /$$  /$$$$$$  /$$$$$$$  /$$$$$$$$ /$$$$$$$$ /$$     /$$ /$$$$$$$$
| $$$ | $$ /$$__  $$| $$__  $$| $$_____/| $$_____/|  $$   /$$/| $$_____/
| $$$$| $$| $$  \ $$| $$  \ $$| $$      | $$       \  $$ /$$/ | $$      
| $$ $$ $$| $$  | $$| $$  | $$| $$$$$   | $$$$$     \  $$$$/  | $$$$$   
| $$  $$$$| $$  | $$| $$  | $$| $$__/   | $$__/      \  $$/   | $$__/   
| $$\  $$$| $$  | $$| $$  | $$| $$      | $$          | $$    | $$      
| $$ \  $$|  $$$$$$/| $$$$$$$/| $$$$$$$$| $$$$$$$$    | $$    | $$$$$$$$
|__/  \__/ \______/ |_______/ |________/|________/    |__/    |________/
                                    
"""
    print(banner)

def main():
    print_banner()

    parser = argparse.ArgumentParser(description="NodeEye - Network Analysis Tool")
    parser.add_argument(
        "-s", "--subnet", type=str, help="Subnet da analizzare (es. 192.168.1.0/24)"
    )
    args = parser.parse_args()

    if args.subnet:
        # Se la subnet viene passata da linea di comando, validala
        network = get_valid_subnet_from_input(args.subnet)
    else:
        # Altrimenti chiedi all'utente interattivamente
        network = get_valid_subnet()

    print(f"Subnet selezionata: {network}")
    # Qui puoi poi proseguire con scansione o analisi

if __name__ == "__main__":
    main()

