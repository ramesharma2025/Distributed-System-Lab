import java.util.Scanner;

class Bullys {
    static int n;
    static int[] status = new int[100];    // 1 = active, 0 = inactive
    static int coordinator;

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);

        System.out.println("Enter the number of processes:");
        n = in.nextInt();

        // Input status of each process
        for (int i = 0; i < n; i++) {
            System.out.println("For process " + (i + 1) + ":");
            System.out.print("Status (1 = active, 0 = inactive): ");
            status[i] = in.nextInt();
        }

        System.out.println("Which process will initiate election?");
        int initiator = in.nextInt();

        if (status[initiator - 1] == 0) {
            System.out.println("This process is inactive and cannot initiate an election.");
        } else {
            elect(initiator);
            System.out.println("Final coordinator is process " + coordinator);
        }
    }

    static void elect(int initiatorId) {
        int initiator = initiatorId - 1; // Convert to 0-based index
        boolean higherResponded = false;

        for (int i = initiator + 1; i < n; i++) {
            if (status[i] == 1) {
                System.out.println("Process " + (initiator + 1) + " sends election message to process " + (i + 1));
                higherResponded = true;
                elect(i + 1); // Higher process takes over election
            }
        }

        if (!higherResponded) {
            coordinator = initiator + 1; // No higher active process → this one becomes coordinator
        }
    }
}
