import java.io.*;
import java.net.*;
class ser
{
public static void main(String[] args) throws Exception
{
//creates a new ServerSocket object named sersock that listens on port 3000 for incoming client connections.
ServerSocket sersock = new ServerSocket(3000);
System.out.println("Server ready");
//e waits for a client connection on the ServerSocket object sersock.
Socket sock = sersock.accept( );
//retrieves the output stream associated with the Socket object sock and assigns it to the OutputStream variable ostream. This output stream can be used to send data from the server to the connected client.
OutputStream ostream = sock.getOutputStream();
// creates a new PrintWriter object named pwrite that wraps the OutputStream object ostream. This PrintWriter is used to send character-based data to the connected client.
PrintWriter pwrite = new PrintWriter(ostream, true);
//retrieves the input stream associated with the Socket object sock and assigns it to the InputStream variable istream. This input stream can be used to receive data from the connected client.
InputStream istream = sock.getInputStream();
//BufferedReader is used to read character-based data from the input stream.
BufferedReader receiveRead = new BufferedReader(new InputStreamReader(istream));
String fun;
int a,b,c;
//while(true)
//{
    // readLine used to read a line of text from an input stream. 
fun = receiveRead.readLine();
a = Integer.parseInt(receiveRead.readLine());
b = Integer.parseInt(receiveRead.readLine());
if(fun != null)
System.out.println("Operation : "+fun);
System.out.println("Parameter 1 : "+a);
System.out.println("Parameter 2 : "+b);
if(fun.compareTo("add")==0)
{
c=a+b;
System.out.println("Addition  = "+c);
pwrite.println("Addition here = "+c);
}
if(fun.compareTo("sub")==0)
{
c=a-b;
System.out.println("Substraction = "+c);
pwrite.println("Substraction = "+c);
}
if(fun.compareTo("mul")==0)
{
c=a*b;
System.out.println("Multiplication = "+c);
pwrite.println("Multiplication = "+c);
}
if(fun.compareTo("div")==0)

{
c=a/b;
System.out.println("Division = "+c);
pwrite.println("Division = "+c);
}
System.out.flush();
//}
}
}