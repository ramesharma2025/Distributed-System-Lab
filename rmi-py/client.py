# client.py
import Pyro4

def main():
    ns = Pyro4.locateNS()  # Find the Pyro4 nameserver
    uri = ns.lookup("my_remote_object")  # Look up the remote object by name

    remote_object = Pyro4.Proxy(uri)  # Create a proxy for the remote object

    name = input("Enter your name: ")
    result = remote_object.remote_method(name)  # Invoke the remote method

    print(result)

if __name__ == "__main__":
    main()
