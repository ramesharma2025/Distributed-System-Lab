# server.py
import Pyro4

@Pyro4.expose
class MyRemoteObject:
    def remote_method(self, name):
        return f"Hello, {name}!"

def main():
    daemon = Pyro4.Daemon()  # Create a Pyro4 daemon
    uri = daemon.register(MyRemoteObject())  # Register the remote object

    ns = Pyro4.locateNS()  # Find the Pyro4 nameserver
    ns.register("my_remote_object", uri)  # Register the remote object with a name

    print("Ready to accept remote method invocations.")
    daemon.requestLoop()

if __name__ == "__main__":
    main()
