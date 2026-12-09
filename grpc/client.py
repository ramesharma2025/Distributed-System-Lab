import grpc

import student_pb2
import student_pb2_grpc


def run():

    # Connect to the gRPC server
    with grpc.insecure_channel("localhost:50051") as channel:

        # Create client stub
        stub = student_pb2_grpc.StudentServiceStub(channel)

        id = int(input("Enter student id:"))

        # Prepare request
        request = student_pb2.StudentRequest(
            student_id=id
        )   

        try:
            # Invoke remote method
            response = stub.GetStudent(request)

            print("Student Details")
            print("----------------------")
            print("ID:", response.student_id)
            print("Name:", response.name)
            print("Department:", response.department)
            print("Email:", response.email)

        except grpc.RpcError as error:
            print("RPC Error:", error.code())
            print("Details:", error.details())


if __name__ == "__main__":
    run()