import os

def create_servlet_app(path, index_html, config_xml, servlet_java, java_name):
    # Standard Tomcat structure
    classes_dir = os.path.join(path, "WEB-INF", "classes")
    if not os.path.exists(classes_dir):
        os.makedirs(classes_dir)
        
    with open(os.path.join(path, "index.html"), "w", encoding="utf-8") as f: f.write(index_html)
    with open(os.path.join(path, "WEB-INF", "web.xml"), "w", encoding="utf-8") as f: f.write(config_xml)
    
    # Store source file in classes for students to compile
    with open(os.path.join(classes_dir, java_name), "w", encoding="utf-8") as f: f.write(servlet_java)


# Q16: Servlet Login
q16_path = "b:/codes/wadlab/q16-servlet-login"
q16_html = """<!DOCTYPE html>
<html>
<head>
    <title>Servlet Login</title>
</head>
<body style="font-family:Arial; text-align:center; padding:50px;">
    <h2>User Login</h2>
    <form action="login" method="post">
        Username: <input type="text" name="uname" required><br><br>
        Password: <input type="password" name="pass" required><br><br>
        <input type="submit" value="Login">
    </form>
</body>
</html>"""
q16_xml = """<web-app xmlns="http://xmlns.jcp.org/xml/ns/javaee" version="3.1">
    <servlet>
        <servlet-name>LoginServlet</servlet-name>
        <servlet-class>LoginServlet</servlet-class>
    </servlet>
    <servlet-mapping>
        <servlet-name>LoginServlet</servlet-name>
        <url-pattern>/login</url-pattern>
    </servlet-mapping>
</web-app>"""
q16_java = """import java.io.*;
import javax.servlet.*;
import javax.servlet.http.*;
import java.sql.*;

public class LoginServlet extends HttpServlet {
    public void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        response.setContentType("text/html");
        PrintWriter out = response.getWriter();
        
        String u = request.getParameter("uname");
        String p = request.getParameter("pass");
        
        try {
            Class.forName("com.mysql.cj.jdbc.Driver");
            Connection con = DriverManager.getConnection("jdbc:mysql://localhost:3306/labdb", "root", "root");
            
            PreparedStatement ps = con.prepareStatement("select * from users where username=? and password=?");
            ps.setString(1, u);
            ps.setString(2, p);
            
            ResultSet rs = ps.executeQuery();
            if(rs.next()) {
                out.println("<h2>Welcome " + u + "! Login Successful.</h2>");
            } else {
                out.println("<h2>Invalid Username or Password!</h2><a href='index.html'>Try Again</a>");
            }
            con.close();
        } catch(Exception e) {
            out.println(e);
        }
    }
}"""
create_servlet_app(q16_path, q16_html, q16_xml, q16_java, "LoginServlet.java")

# Q17: Servlet Registration
q17_path = "b:/codes/wadlab/q17-servlet-registration"
q17_html = """<!DOCTYPE html>
<html>
<head>
    <title>Registration Page</title>
</head>
<body style="font-family:Arial; text-align:center; padding:50px;">
    <h2>User Registration</h2>
    <form action="register" method="post">
        Name: <input type="text" name="name" required><br><br>
        Email: <input type="email" name="email" required><br><br>
        Username: <input type="text" name="uname" required><br><br>
        Password: <input type="password" name="pass" required><br><br>
        <input type="submit" value="Register">
    </form>
</body>
</html>"""
q17_xml = """<web-app xmlns="http://xmlns.jcp.org/xml/ns/javaee" version="3.1">
    <servlet>
        <servlet-name>RegisterServlet</servlet-name>
        <servlet-class>RegisterServlet</servlet-class>
    </servlet>
    <servlet-mapping>
        <servlet-name>RegisterServlet</servlet-name>
        <url-pattern>/register</url-pattern>
    </servlet-mapping>
</web-app>"""
q17_java = """import java.io.*;
import javax.servlet.*;
import javax.servlet.http.*;
import java.sql.*;

public class RegisterServlet extends HttpServlet {
    public void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        response.setContentType("text/html");
        PrintWriter out = response.getWriter();
        
        String name = request.getParameter("name");
        String email = request.getParameter("email");
        String uname = request.getParameter("uname");
        String pass = request.getParameter("pass");
        
        try {
            Class.forName("com.mysql.cj.jdbc.Driver");
            Connection con = DriverManager.getConnection("jdbc:mysql://localhost:3306/labdb", "root", "root");
            
            // Assuming table: CREATE TABLE users (name VARCHAR(50), email VARCHAR(50), username VARCHAR(50), password VARCHAR(50));
            PreparedStatement ps = con.prepareStatement("insert into users values(?,?,?,?)");
            ps.setString(1, name);
            ps.setString(2, email);
            ps.setString(3, uname);
            ps.setString(4, pass);
            
            int i = ps.executeUpdate();
            if(i > 0) {
                out.println("<h2>Registration Successful!</h2>");
            }
            con.close();
        } catch(Exception e) {
            out.println(e);
        }
    }
}"""
create_servlet_app(q17_path, q17_html, q17_xml, q17_java, "RegisterServlet.java")


# Q18: Servlet Shopping Cart Transfer
q18_path = "b:/codes/wadlab/q18-servlet-shopping-cart"
q18_html = """<!DOCTYPE html>
<html>
<head>
    <title>Shopping Cart Transfer</title>
</head>
<body style="font-family:Arial; text-align:center; padding:50px;">
    <h2>Select Products for Cart</h2>
    <form action="cart" method="post">
        <input type="checkbox" name="product" value="Laptop"> Laptop (Rs.50000)<br>
        <input type="checkbox" name="product" value="Smartphone"> Smartphone (Rs.20000)<br>
        <input type="checkbox" name="product" value="Headphones"> Headphones (Rs.2500)<br>
        <br>
        <input type="submit" value="Add to Database Catalogue">
    </form>
</body>
</html>"""
q18_xml = """<web-app xmlns="http://xmlns.jcp.org/xml/ns/javaee" version="3.1">
    <servlet>
        <servlet-name>CartServlet</servlet-name>
        <servlet-class>CartServlet</servlet-class>
    </servlet>
    <servlet-mapping>
        <servlet-name>CartServlet</servlet-name>
        <url-pattern>/cart</url-pattern>
    </servlet-mapping>
</web-app>"""
q18_java = """import java.io.*;
import javax.servlet.*;
import javax.servlet.http.*;
import java.sql.*;

public class CartServlet extends HttpServlet {
    public void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        response.setContentType("text/html");
        PrintWriter out = response.getWriter();
        
        String[] products = request.getParameterValues("product");
        
        if (products == null || products.length == 0) {
            out.println("<h2>No products selected.</h2><a href='index.html'>Go back</a>");
            return;
        }
        
        try {
            Class.forName("com.mysql.cj.jdbc.Driver");
            Connection con = DriverManager.getConnection("jdbc:mysql://localhost:3306/labdb", "root", "root");
            
            // table: CREATE TABLE cart (product_name VARCHAR(100));
            PreparedStatement ps = con.prepareStatement("insert into cart(product_name) values(?)");
            
            int count = 0;
            for (String p : products) {
                ps.setString(1, p);
                count += ps.executeUpdate();
            }
            
            out.println("<h2>" + count + " product(s) successfully added to the database catalogue!</h2>");
            out.println("<ul>");
            for (String p : products) out.println("<li>" + p + "</li>");
            out.println("</ul>");
            
            con.close();
        } catch(Exception e) {
            out.println(e);
        }
    }
}"""
create_servlet_app(q18_path, q18_html, q18_xml, q18_java, "CartServlet.java")
