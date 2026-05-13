import java.sql.*;
import java.util.Scanner;

public class StudentSearch {
    // Database credentials
    static final String DB_URL = "jdbc:mysql://localhost:3306/labdb";
    static final String USER = "root";
    static final String PASS = "admin"; // Change according to your MySQL setup

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        try (Connection conn = DriverManager.getConnection(DB_URL, USER, PASS)) {
            
            System.out.println("=== Search Student Database ===");
            System.out.print("Enter Student ID to Search: ");
            int searchId = sc.nextInt();

            String query = "SELECT * FROM Student WHERE id=?";
            PreparedStatement pstmt = conn.prepareStatement(query);
            pstmt.setInt(1, searchId);

            ResultSet rs = pstmt.executeQuery();

            if (rs.next()) {
                System.out.println("\n--- Student Found ---");
                System.out.println("ID   : " + rs.getInt("id"));
                System.out.println("Name : " + rs.getString("name"));
                System.out.println("Age  : " + rs.getInt("age"));
                System.out.println("---------------------\n");
            } else {
                System.out.println("\nStudent with ID " + searchId + " not found.\n");
            }

        } catch (SQLException e) {
            e.printStackTrace();
            System.out.println("\nEnsure you have created 'labdb' database, 'Student' table exists, and updated username/password.");
        }
    }
}
