import java.io.*;
import java.net.*;
class cli
{
public static void main(String[] args) throws Exception
{
Socket sock = new Socket("localhost", 3000);
//Java BufferedReader class is used to read the text from a character-based input stream.
BufferedReader keyRead = new BufferedReader(new InputStreamReader(System.in));
OutputStream ostream = sock.getOutputStream();
PrintWriter pwrite = new PrintWriter(ostream, true);
InputStream istream = sock.getInputStream();
BufferedReader receiveRead = new BufferedReader(new InputStreamReader(istream));
System.out.println("Client ready, type and press Enter key");
String receiveMessage, sendMessage1,sendMessage2, sendMessage3, temp;
//while(true)
//{
System.out.println("\nEnter operation to perform(add,sub,mul,div)....");
temp = keyRead.readLine();
sendMessage1=temp.toLowerCase();
System.out.println("Enter first parameter :");
sendMessage2 = keyRead.readLine();
System.out.println("Enter second parameter : ");
sendMessage3 = keyRead.readLine();
pwrite.println(sendMessage1);
pwrite.println(sendMessage2);
pwrite.println(sendMessage3);
if((receiveMessage = receiveRead.readLine()) != null)
System.out.println(receiveMessage);
//}
}
}

/*
Create a new Socket object named sock and connect it to the server running on "localhost" (your own machine) at port 3000.

Create a BufferedReader object named keyRead to read input from the user via the standard input stream.

Create an OutputStream object named ostream to send data to the server.

Create a PrintWriter object named pwrite to write data to the output stream.

Create an InputStream object named istream to receive data from the server.

Create a BufferedReader object named receiveRead to read data from the input stream.s
*/