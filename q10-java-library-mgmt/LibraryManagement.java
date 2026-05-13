import java.sql.*;
import java.util.Scanner;

public class LibraryManagement {
    static final String DB_URL = "jdbc:mysql://localhost:3306/labdb";
    static final String USER = "root";
    static final String PASS = "admin";

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        try (Connection conn = DriverManager.getConnection(DB_URL, USER, PASS);
             Statement stmt = conn.createStatement()) {

            // Create table
            String createTableSQL = "CREATE TABLE IF NOT EXISTS Book " +
                    "(id INTEGER PRIMARY KEY, " +
                    " title VARCHAR(255), " +
                    " author VARCHAR(255))";
            stmt.executeUpdate(createTableSQL);

            while (true) {
                System.out.println("=== Library Management ===");
                System.out.println("1. Add Book");
                System.out.println("2. View Books");
                System.out.println("3. Update Book");
                System.out.println("4. Delete Book");
                System.out.println("5. Exit");
                System.out.print("Choice: ");
                int choice = sc.nextInt();

                if (choice == 1) {
                    System.out.print("Enter ID: "); int id = sc.nextInt(); sc.nextLine();
                    System.out.print("Enter Title: "); String title = sc.nextLine();
                    System.out.print("Enter Author: "); String author = sc.nextLine();
                    PreparedStatement pstmt = conn.prepareStatement("INSERT INTO Book VALUES (?, ?, ?)");
                    pstmt.setInt(1, id); pstmt.setString(2, title); pstmt.setString(3, author);
                    pstmt.executeUpdate();
                    System.out.println("Book added successfully!\n");
                } 
                else if (choice == 2) {
                    ResultSet rs = stmt.executeQuery("SELECT * FROM Book");
                    System.out.println("\nID\tTitle\t\tAuthor");
                    while (rs.next()) {
                        System.out.println(rs.getInt("id") + "\t" + rs.getString("title") + "\t\t" + rs.getString("author"));
                    }
                    System.out.println();
                } 
                else if (choice == 3) {
                    System.out.print("Enter Book ID to update: "); int id = sc.nextInt(); sc.nextLine();
                    System.out.print("Enter New Title: "); String title = sc.nextLine();
                    System.out.print("Enter New Author: "); String author = sc.nextLine();
                    PreparedStatement pstmt = conn.prepareStatement("UPDATE Book SET title=?, author=? WHERE id=?");
                    pstmt.setString(1, title); pstmt.setString(2, author); pstmt.setInt(3, id);
                    if(pstmt.executeUpdate() > 0) System.out.println("Updated!\n");
                    else System.out.println("Not Found!\n");
                } 
                else if (choice == 4) {
                    System.out.print("Enter ID to delete: "); int id = sc.nextInt();
                    PreparedStatement pstmt = conn.prepareStatement("DELETE FROM Book WHERE id=?");
                    pstmt.setInt(1, id);
                    if(pstmt.executeUpdate() > 0) System.out.println("Deleted!\n");
                    else System.out.println("Not Found!\n");
                } 
                else if (choice == 5) {
                    break;
                }
            }
        } catch (SQLException e) {
            e.printStackTrace();
        }
    }
}
