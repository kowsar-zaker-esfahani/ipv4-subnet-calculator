import ipaddress


def calculate_subnet(cidr_input: str) -> dict:
    """Calculates IPv4 subnet details from a CIDR or IP/Netmask string."""
    network = ipaddress.IPv4Network(cidr_input.strip(), strict=False)
    total_addresses = network.num_addresses

    if total_addresses > 2:
        usable_hosts = total_addresses - 2
        first_usable = str(network.network_address + 1)
        last_usable = str(network.broadcast_address - 1)
        host_range = f"{first_usable} - {last_usable}"
    else:
        usable_hosts = 0
        host_range = "N/A (no standard host range)"

    return {
        "Network Address": str(network.network_address),
        "Broadcast Address": str(network.broadcast_address),
        "Subnet Mask": str(network.netmask),
        "CIDR Prefix": f"/{network.prefixlen}",
        "Usable Host Range": host_range,
        "Total Addresses": total_addresses,
        "Usable Hosts": usable_hosts,
        "Private Network": "Yes" if network.is_private else "No",
    }


def print_result(details: dict) -> None:
    """Prints the calculated subnet information in a readable format."""
    print("\n--- Subnet Analysis Result ---")
    for label, value in details.items():
        print(f"{label:<20}: {value}")
    print("-" * 30 + "\n")


def main() -> None:
    print("IPv4 Subnet Calculator (type 'q' to quit)")
    print("Example inputs: 192.168.1.10/24 or 10.0.0.0/255.255.0.0\n")

    while True:
        user_input = input("Enter IPv4 address with mask: ").strip()

        if user_input.lower() == "q":
            print("Exiting calculator.")
            break

        try:
            result = calculate_subnet(user_input)
            print_result(result)
        except ValueError as error:
            print(f"Invalid input: {error}\n")

main()