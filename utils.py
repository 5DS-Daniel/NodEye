import ipaddress

def get_valid_subnet():
    """
    Chiede all'utente di inserire una subnet valida in maniera interattiva.
    """
    while True:
        subnet_input = input("Inserisci la subnet da analizzare (es. 192.168.1.0/24): ").strip()
        network = validate_subnet(subnet_input)
        if network:
            return network
        print("Subnet non valida! Riprova.")

def get_valid_subnet_from_input(subnet_input):
    """
    Valida la subnet passata da riga di comando.
    """
    network = validate_subnet(subnet_input)
    if network:
        return network
    else:
        print("Subnet passata da parametro non valida!")
        # Chiedi interattivamente come fallback
        return get_valid_subnet()

def validate_subnet(subnet_input, min_hosts=2, max_hosts=4096):
    """
    Verifica che la subnet inserita sia valida e rientri nei limiti.
    Restituisce un oggetto ip_network o None se non valida.
    """
    try:
        network = ipaddress.ip_network(subnet_input, strict=False)
        num_hosts = network.num_addresses
        if num_hosts < min_hosts or num_hosts > max_hosts:
            return None
        return network
    except ValueError:
        return None
