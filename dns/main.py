import time
import matplotlib.pyplot as plt
import networkx as nx

# 1. Define the DNS Data (The "Phonebook" of our simulated internet)
dns_registry = {
    "root": {".com": "TLD_COM_Server", ".org": "TLD_ORG_Server"},
    "tld_com": {"google.com": "Auth_Google", "example.com": "Auth_Example"},
    "tld_org": {"wikipedia.org": "Auth_Wikipedia"},
    "authoritative": {
        "google.com": "142.250.190.46",
        "example.com": "93.184.216.34",
        "wikipedia.org": "103.102.166.224",
    },
}


class DNSSimulator:

    def __init__(self):
        self.G = nx.DiGraph()
        self.setup_network()

    def setup_network(self):
        # Add Client Devices
        self.clients = ["Laptop_A", "Smartphone_B", "Desktop_C"]

        # Add DNS Infrastructure Nodes
        self.dns_servers = [
            "Local_Resolver",
            "Root_Server",
            "TLD_COM_Server",
            "TLD_ORG_Server",
            "Auth_Google",
            "Auth_Example",
            "Auth_Wikipedia",
        ]

        self.G.add_nodes_from(self.clients, type="client")
        self.G.add_nodes_from(self.dns_servers, type="server")

        # Connect Clients to the Local Resolver
        for client in self.clients:
            self.G.add_edge(client, "Local_Resolver")

        # Connect Infrastructure (Hierarchical Backbone)
        self.G.add_edge("Local_Resolver", "Root_Server")
        self.G.add_edge("Root_Server", "TLD_COM_Server")
        self.G.add_edge("Root_Server", "TLD_ORG_Server")
        self.G.add_edge("TLD_COM_Server", "Auth_Google")
        self.G.add_edge("TLD_COM_Server", "Auth_Example")
        self.G.add_edge("TLD_ORG_Server", "Auth_Wikipedia")

        # Layout positioning for a clean visual tree
        self.pos = {
            "Laptop_A": (-2, 4),
            "Smartphone_B": (-2, 2),
            "Desktop_C": (-2, 0),
            "Local_Resolver": (0, 2),
            "Root_Server": (2, 2),
            "TLD_COM_Server": (4, 3),
            "TLD_ORG_Server": (4, 1),
            "Auth_Google": (6, 4),
            "Auth_Example": (6, 2.5),
            "Auth_Wikipedia": (6, 1),
        }

    def draw_network(self, active_edges=None, current_step=""):
        """Renders the network state."""
        plt.clf()  # Clear previous frame
        plt.figure(1, figsize=(12, 7))
        plt.title(f"DNS Resolution Simulation\n{current_step}", fontsize=14)

        # Color coding nodes
        node_colors = [
            "skyblue" if self.G.nodes[n]["type"] == "client" else "lightgreen"
            for n in self.G
        ]

        # Draw base network
        nx.draw_networkx_nodes(
            self.G, self.pos, node_color=node_colors, node_size=2000
        )
        nx.draw_networkx_labels(self.G, self.pos, font_size=9, font_weight="bold")

        # Draw default edges
        nx.draw_networkx_edges(
            self.G, self.pos, edgelist=self.G.edges(), edge_color="gray", width=1
        )

        # Highlight active traversal edges if any exist
        if active_edges:
            nx.draw_networkx_edges(
                self.G,
                self.pos,
                edgelist=active_edges,
                edge_color="red",
                width=3,
                arrowsize=20,
            )

        plt.axis("off")
        plt.pause(1.5)  # Pause to create animation effect

    def resolve_domain(self, client, domain):
        """Simulates iterative/recursive DNS lookup visually step-by-step."""
        print(f"\n[+] {client} wants to resolve: {domain}")

        # Step 1: Client to Local Resolver
        self.draw_network(
            [(client, "Local_Resolver")],
            f"{client} querying Local Resolver for {domain}",
        )

        # Parse extension (e.g., .com)
        ext = "." + domain.split(".")[-1]

        # Step 2: Local Resolver to Root
        self.draw_network(
            [("Local_Resolver", "Root_Server")],
            f"Local Resolver asks Root Server ('.') for {ext}",
        )
        tld_server = dns_registry["root"].get(ext)

        if not tld_server:
            print("NXDOMAIN: Root doesn't know this TLD.")
            return

        # Step 3: Root points to TLD Server
        self.draw_network(
            [("Root_Server", tld_server)], f"Root refers to {tld_server}"
        )

        # Step 4: Local Resolver to TLD Server
        tld_key = "tld_com" if ext == ".com" else "tld_org"
        auth_server = dns_registry[tld_key].get(domain)

        self.draw_network(
            [(tld_server, auth_server)], f"TLD refers to Auth Server: {auth_server}"
        )

        # Step 5: Fetch IP from Authoritative Server
        ip_address = dns_registry["authoritative"].get(domain)
        self.draw_network(
            [(auth_server, "Local_Resolver")],
            f"{auth_server} returns IP: {ip_address} to Resolver",
        )

        # Step 6: Return final IP to Client
        self.draw_network(
            [("Local_Resolver", client)],
            f"Success! {client} received IP {ip_address}",
        )
        print(f"[Success] {domain} resolved to {ip_address}")


# --- Execution Block ---
if __name__ == "__main__":
    # Turn on interactive plotting mode
    plt.ion()

    sim = DNSSimulator()

    # Let's run a few query simulations
    sim.resolve_domain("Laptop_A", "google.com")
    sim.resolve_domain("Smartphone_B", "wikipedia.org")

    # Keep window open at the end
    plt.ioff()
    plt.show()