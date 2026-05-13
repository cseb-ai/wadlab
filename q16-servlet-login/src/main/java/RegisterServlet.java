import java.io.*;
import javax.servlet.*;
import javax.servlet.http.*;
import java.sql.*;

public class RegisterServlet extends HttpServlet {

    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        response.setContentType("text/html");

        String username = request.getParameter("username");
        String password = request.getParameter("password");
        String email    = request.getParameter("email");

        try {
            Connection con = DBConnection.getConnection();

            if (con == null) {
                response.getWriter().println("Database Connection Failed ❌");
                return;
            }

            PreparedStatement ps = con.prepareStatement(
                "INSERT INTO users(username, password, email) VALUES(?, ?, ?)"
            );

            ps.setString(1, username);
            ps.setString(2, password);
            ps.setString(3, email);

            int i = ps.executeUpdate();

            if (i > 0) {
                // Redirect to login page after successful registration
                response.sendRedirect("index.html");
            } else {
                response.getWriter().println("Registration Failed ❌");
            }

        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}
