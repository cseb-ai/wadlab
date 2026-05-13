import java.io.*;
import javax.servlet.*;
import javax.servlet.http.*;

public class GetCookieServlet extends HttpServlet {
    private static final long serialVersionUID = 1L;

    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        // Send a Bootstrap-styled HTML response
        response.setContentType("text/html");
        PrintWriter out = response.getWriter();

        out.println("<!DOCTYPE html>");
        out.println("<html>");
        out.println("<head>");
        out.println("    <title>Get Cookie</title>");
        out.println("    <link href='https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css' rel='stylesheet'>");
        out.println("</head>");
        out.println("<body class='bg-light'>");
        out.println("    <div class='container d-flex justify-content-center align-items-center vh-100'>");
        out.println("        <div class='card p-4 shadow text-center'>");

        // Read all cookies and find "username"
        Cookie[] cookies = request.getCookies();
        String name = null;

        if (cookies != null) {
            for (Cookie c : cookies) {
                if (c.getName().equals("username")) {
                    name = c.getValue();
                }
            }
        }

        // Display welcome message or error if no cookie found
        if (name != null) {
            out.println("            <h2 class='text-success'>Welcome " + name + " &#128075;</h2>");
        } else {
            out.println("            <h2 class='text-danger'>No Cookie Found</h2>");
        }

        out.println("            <br>");
        out.println("            <a href='index.html' class='btn btn-primary'>Go Back</a>");
        out.println("        </div>");
        out.println("    </div>");
        out.println("</body>");
        out.println("</html>");
    }
}
