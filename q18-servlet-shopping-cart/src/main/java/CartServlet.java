import java.io.*;
import javax.servlet.*;
import javax.servlet.http.*;
import java.sql.*;

public class CartServlet extends HttpServlet {

    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        response.setContentType("text/html");

        // Get all selected products (checkbox values)
        String[] products = request.getParameterValues("product");

        try {
            Connection con = DBConnection.getConnection();

            PreparedStatement ps = con.prepareStatement(
                "INSERT INTO cart(product_name, price) VALUES (?, ?)"
            );

            double total = 0;

            if (products != null) {
                for (String p : products) {

                    // Each value is "Name-Price" e.g. "Laptop-50000"
                    String[] data  = p.split("-");
                    String name    = data[0];
                    double price   = Double.parseDouble(data[1]);

                    ps.setString(1, name);
                    ps.setDouble(2, price);
                    ps.executeUpdate();

                    total += price;
                }
            }

            // Pass selected items and total to success.jsp
            request.setAttribute("total", total);
            request.setAttribute("items", products);

            RequestDispatcher rd = request.getRequestDispatcher("success.jsp");
            rd.forward(request, response);

        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}
