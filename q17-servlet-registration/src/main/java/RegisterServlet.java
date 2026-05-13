import java.io.*;
import servlet.http.*;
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
                "INSERT INTO register(username, password, email) VALUES(?, ?, ?)"
            );

            ps.setString(1, username);
            ps.setString(2, password);
            ps.setString(3, email);

            int i = ps.executeUpdate();

            if (i > 0) {
                // Pass submitted details to success.jsp
                request.setAttribute("username", username);
                request.setAttribute("email", email);

                RequestDispatcher rd = request.getRequestDispatcher("success.jsp");
                rd.forward(request, response);

            } else {
                response.getWriter().println("Registration Failed ❌");
            }

        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}
