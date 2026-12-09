import grpc
from concurrent import futures

import student_pb2
import student_pb2_grpc


# Implement the Student Service
class StudentService(student_pb2_grpc.StudentServiceServicer):

    def GetStudent(self, request, context):

        # Sample student database
        students = {
            101: {
                "name": "Ram Sharma",
                "department": "Computer Engineering",
                "email": "ram@example.com"
            },
            102: {
                "name": "Sita Thapa",
                "department": "Electronics Engineering",
                "email": "sita@example.com"
            }
        }

        student = students.get(request.student_id)

        if student is None:
            context.abort(
                grpc.StatusCode.NOT_FOUND,
                "Student not found"
            )

        # Return student information
        return student_pb2.StudentResponse(
            student_id=request.student_id,
            name=student["name"],
            department=student["department"],
            email=student["email"]
        )


# Start gRPC server
def serve():

    server = grpc.server(
        futures.ThreadPoolExecutor(max_workers=10)
    )

    student_pb2_grpc.add_StudentServiceServicer_to_server(
        StudentService(), server
    )

    server.add_insecure_port("[::]:50051")

    server.start()

    print("gRPC server running on port 50051")

    server.wait_for_termination()


if __name__ == "__main__":
    serve()