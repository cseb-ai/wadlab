import java.io.*;
import javax.servlet.*;
import javax.servlet.http.*;
import java.sql.*;

public class LoginServlet extends HttpServlet {

    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        response.setContentType("text/html");

        String username = request.getParameter("username");
        String password = request.getParameter("password");

        try {
            Connection con = DBConnection.getConnection();

            if (con == null) {
                response.getWriter().println("Database Connection Failed ❌");
                return;
            }

            PreparedStatement ps = con.prepareStatement(
                "SELECT * FROM users WHERE username=? AND password=?"
            );

            ps.setString(1, username);
            ps.setString(2, password);

            ResultSet rs = ps.executeQuery();

            if (rs.next()) {

                // Pass user details to success.jsp via request attributes
                request.setAttribute("username", rs.getString("username"));
                request.setAttribute("email", rs.getString("email"));

                RequestDispatcher rd = request.getRequestDispatcher("success.jsp");
                rd.forward(request, response);

            } else {
                response.getWriter().println("Invalid Login ❌ <br><a href='index.html'>Try Again</a>");
            }

        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}
