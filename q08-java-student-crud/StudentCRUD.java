import java.sql.*;
import java.util.Scanner;

public class StudentCRUD {
    // Database credentials
    static final String DB_URL = "jdbc:mysql://localhost:3306/labdb";
    static final String USER = "root";
    static final String PASS = "admin"; // Change according to your MySQL setup

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        try (Connection conn = DriverManager.getConnection(DB_URL, USER, PASS);
             Statement stmt = conn.createStatement()) {

            // Create table if not exists
            String createTableSQL = "CREATE TABLE IF NOT EXISTS Student " +
                    "(id INTEGER not NULL, " +
                    " name VARCHAR(255), " +
                    " age INTEGER, " +
                    " PRIMARY KEY ( id ))";
            stmt.executeUpdate(createTableSQL);

            while (true) {
                System.out.println("=== Student Management CRUD ===");
                System.out.println("1. Insert Student");
                System.out.println("2. Display All Students");
                System.out.println("3. Update Student");
                System.out.println("4. Delete Student");
                System.out.println("5. Exit");
                System.out.print("Enter your choice: ");
                int choice = sc.nextInt();

                if (choice == 1) {
                    System.out.print("Enter ID: ");
                    int id = sc.nextInt();
                    sc.nextLine(); // consume newline
                    System.out.print("Enter Name: ");
                    String name = sc.nextLine();
                    System.out.print("Enter Age: ");
                    int age = sc.nextInt();

                    PreparedStatement pstmt = conn.prepareStatement("INSERT INTO Student (id, name, age) VALUES (?, ?, ?)");
                    pstmt.setInt(1, id);
                    pstmt.setString(2, name);
                    pstmt.setInt(3, age);
                    pstmt.executeUpdate();
                    System.out.println("Student inserted successfully!\n");

                } else if (choice == 2) {
                    ResultSet rs = stmt.executeQuery("SELECT * FROM Student");
                    System.out.println("\nID\tName\t\tAge");
                    System.out.println("---------------------------------");
                    while (rs.next()) {
                        System.out.println(rs.getInt("id") + "\t" + rs.getString("name") + "\t\t" + rs.getInt("age"));
                    }
                    System.out.println();

                } else if (choice == 3) {
                    System.out.print("Enter ID of student to update: ");
                    int id = sc.nextInt();
                    sc.nextLine();
                    System.out.print("Enter New Name: ");
                    String name = sc.nextLine();
                    System.out.print("Enter New Age: ");
                    int age = sc.nextInt();

                    PreparedStatement pstmt = conn.prepareStatement("UPDATE Student SET name=?, age=? WHERE id=?");
                    pstmt.setString(1, name);
                    pstmt.setInt(2, age);
                    pstmt.setInt(3, id);
                    int rows = pstmt.executeUpdate();
                    if(rows > 0) System.out.println("Student updated successfully!\n");
                    else System.out.println("Student not found.\n");

                } else if (choice == 4) {
                    System.out.print("Enter ID of student to delete: ");
                    int id = sc.nextInt();
                    PreparedStatement pstmt = conn.prepareStatement("DELETE FROM Student WHERE id=?");
                    pstmt.setInt(1, id);
                    int rows = pstmt.executeUpdate();
                    if(rows > 0) System.out.println("Student deleted successfully!\n");
                    else System.out.println("Student not found.\n");

                } else if (choice == 5) {
                    System.out.println("Exiting...");
                    break;
                } else {
                    System.out.println("Invalid choice!\n");
                }
            }
        } catch (SQLException e) {
            e.printStackTrace();
            System.out.println("\nEnsure you have created 'labdb' database in MySQL and updated username/password in code.");
        }
    }
}
