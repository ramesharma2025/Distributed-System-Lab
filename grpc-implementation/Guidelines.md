Step 1:

Install Required Libraries
=> pip install grpcio grpcio-tools

Step 2:

Define the Protocol Buffer File
Create a file named citizenship.proto.

Step 3:

Generate Python Files(Compile .proto file into python code):
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. citizenship.proto

Two files will be generated:

1. citizenship_pb2.py : Python classes for request and response messages.
2. citizenship_pb2_grpc.py: Client stub classes, Server service classes.

Step 4:
Create server.py

Step 5:
Create client.py
