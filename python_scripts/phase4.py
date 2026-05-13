import os
import shutil

styles = """
<style>
    body { font-family: 'Segoe UI', Arial, sans-serif; background-color: #f4f6f9; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
    .card { background: white; padding: 40px; border-radius: 10px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); width: 100%; max-width: 400px; text-align: center; }
    h2 { color: #2c3e50; margin-bottom: 20px; }
    input[type="text"], input[type="password"], input[type="email"] { width: 100%; padding: 12px; margin: 10px 0 20px 0; border: 1px solid #ddd; border-radius: 5px; box-sizing: border-box; }
    input[type="submit"], button { background-color: #3498db; color: white; border: none; padding: 12px; width: 100%; border-radius: 5px; cursor: pointer; font-size: 16px; font-weight: bold; }
    input[type="submit"]:hover, button:hover { background-color: #2980b9; }
    .alert { padding: 15px; background-color: #2ecc71; color: white; border-radius: 5px; margin-bottom: 20px; }
    .alert.error { background-color: #e74c3c; }
    a { color: #3498db; text-decoration: none; display: inline-block; margin-top: 15px; }
    a:hover { text-decoration: underline; }
    .product-list { text-align: left; margin: 20px 0; }
    .product-list label { display: block; margin-bottom: 10px; font-size: 16px; }
</style>
"""

# Helper to structure servlet directories cleanly
def write_servlet(path, name, html_content, web_xml, java_content):
    if not os.path.exists(path): os.makedirs(path)
    classes_dir = os.path.join(path, "WEB-INF", "classes")
    if not os.path.exists(classes_dir): os.makedirs(classes_dir)
    
    with open(os.path.join(path, "index.html"), "w", encoding="utf-8") as f: f.write(html_content)
    with open(os.path.join(path, "WEB-INF", "web.xml"), "w", encoding="utf-8") as f: f.write(web_xml)
    with open(os.path.join(classes_dir, f"{name}.java"), "w", encoding="utf-8") as f: f.write(java_content)

# Q14: Java Servlet Cookies
q14_path = "b:/codes/wadlab/q14-java-cookies"
q14_html = f"""<!DOCTYPE html><html><head><title>Java Cookies Store</title>{styles}</head>
<body>
    <div class="card">
        <h2>Servlet Cookie Demo</h2>
        <form action="cookie" method="post">
            <input type="text" name="username" placeholder="Enter your name" required>
            <input type="submit" value="Save Name to Cookie">
        </form>
    </div>
</body></html>"""
q14_xml = """<web-app xmlns="http://xmlns.jcp.org/xml/ns/javaee" version="3.1">
    <servlet><servlet-name>CookieServlet</servlet-name><servlet-class>CookieServlet</servlet-class></servlet>
    <servlet-mapping><servlet-name>CookieServlet</servlet-name><url-pattern>/cookie</url-pattern></servlet-mapping>
</web-app>"""
q14_java = f"""import java.io.*; import javax.servlet.*; import javax.servlet.http.*;
public class CookieServlet extends HttpServlet {{
    public void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {{
        String name = request.getParameter("username");
        Cookie c = new Cookie("user_session", name);
        c.setMaxAge(60*60*24); // 1 Day limit
        response.addCookie(c);
        
        response.setContentType("text/html");
        PrintWriter out = response.getWriter();
        out.println("<html><head>{styles}</head><body><div class='card'>");
        out.println("<div class='alert'>Success! HTTP Response Cookie Added!</div>");
        out.println("<h3>Check your browser cookies. Value saved: <strong>" + name + "</strong></h3>");
        out.println("<a href='index.html'>Go Back</a>");
        out.println("</div></body></html>");
    }}
}}"""
write_servlet(q14_path, "CookieServlet", q14_html, q14_xml, q14_java)

# Q16: Login Servlet
q16_path = "b:/codes/wadlab/q16-servlet-login"
q16_html = f"""<!DOCTYPE html><html><head><title>Secure Login</title>{styles}</head>
<body>
    <div class="card">
        <h2>Secure Login Portal</h2>
        <form action="login" method="post">
            <input type="text" name="uname" placeholder="Username" required>
            <input type="password" name="pass" placeholder="Password" required>
            <input type="submit" value="Authenticate">
        </form>
    </div>
</body></html>"""
q16_xml = """<web-app xmlns="http://xmlns.jcp.org/xml/ns/javaee" version="3.1">
    <servlet><servlet-name>LoginServlet</servlet-name><servlet-class>LoginServlet</servlet-class></servlet>
    <servlet-mapping><servlet-name>LoginServlet</servlet-name><url-pattern>/login</url-pattern></servlet-mapping>
</web-app>"""
q16_java = f"""import java.io.*; import javax.servlet.*; import javax.servlet.http.*; import java.sql.*;
public class LoginServlet extends HttpServlet {{
    public void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {{
        response.setContentType("text/html"); PrintWriter out = response.getWriter();
        String u = request.getParameter("uname"); String p = request.getParameter("pass");
        
        out.println("<html><head>{styles}</head><body><div class='card'>");
        try {{
            Class.forName("com.mysql.cj.jdbc.Driver");
            Connection con = DriverManager.getConnection("jdbc:mysql://localhost:3306/labdb", "root", "admin");
            PreparedStatement ps = con.prepareStatement("select * from users where username=? and password=?");
            ps.setString(1, u); ps.setString(2, p);
            
            ResultSet rs = ps.executeQuery();
            if(rs.next()) {{
                out.println("<div class='alert'>✅ Authentication Successful!</div>");
                out.println("<h2>Welcome back, " + u + "!</h2>");
            }} else {{
                out.println("<div class='alert error'>❌ Invalid Credentials!</div>");
                out.println("<a href='index.html'>Retry Login</a>");
            }}
            con.close();
        }} catch(Exception e) {{
            out.println("<div class='alert error'>Database Error: " + e.getMessage() + "</div>");
        }}
        out.println("</div></body></html>");
    }}
}}"""
write_servlet(q16_path, "LoginServlet", q16_html, q16_xml, q16_java)

# Q17: Registration Servlet
q17_path = "b:/codes/wadlab/q17-servlet-registration"
q17_html = f"""<!DOCTYPE html><html><head><title>User Registration</title>{styles}</head>
<body>
    <div class="card">
        <h2>Create an Account</h2>
        <form action="register" method="post">
            <input type="text" name="name" placeholder="Full Name" required>
            <input type="email" name="email" placeholder="Email Address" required>
            <input type="text" name="uname" placeholder="Choose Username" required>
            <input type="password" name="pass" placeholder="Create Password" required>
            <input type="submit" value="Register Now">
        </form>
    </div>
</body></html>"""
q17_xml = """<web-app xmlns="http://xmlns.jcp.org/xml/ns/javaee" version="3.1">
    <servlet><servlet-name>RegisterServlet</servlet-name><servlet-class>RegisterServlet</servlet-class></servlet>
    <servlet-mapping><servlet-name>RegisterServlet</servlet-name><url-pattern>/register</url-pattern></servlet-mapping>
</web-app>"""
q17_java = f"""import java.io.*; import javax.servlet.*; import javax.servlet.http.*; import java.sql.*;
public class RegisterServlet extends HttpServlet {{
    public void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {{
        response.setContentType("text/html"); PrintWriter out = response.getWriter();
        
        String name = request.getParameter("name");
        String email = request.getParameter("email");
        String uname = request.getParameter("uname");
        String pass = request.getParameter("pass");
        
        out.println("<html><head>{styles}</head><body><div class='card'>");
        try {{
            Class.forName("com.mysql.cj.jdbc.Driver");
            Connection con = DriverManager.getConnection("jdbc:mysql://localhost:3306/labdb", "root", "admin");
            PreparedStatement ps = con.prepareStatement("insert into users(name, email, username, password) values(?,?,?,?)");
            ps.setString(1, name); ps.setString(2, email); ps.setString(3, uname); ps.setString(4, pass);
            
            if(ps.executeUpdate() > 0) {{
                out.println("<div class='alert'>✅ Registration Successful!</div>");
                out.println("<p>Your account (<strong>" + uname + "</strong>) is ready.</p>");
            }} else {{
                out.println("<div class='alert error'>Registration Failed. Please try again.</div>");
            }}
            out.println("<a href='index.html'>Go Back</a>");
            con.close();
        }} catch(Exception e) {{
            out.println("<div class='alert error'>Database Error: " + e.getMessage() + "</div>");
        }}
        out.println("</div></body></html>");
    }}
}}"""
write_servlet(q17_path, "RegisterServlet", q17_html, q17_xml, q17_java)

# Q18: Cart Transfer Servlet
q18_path = "b:/codes/wadlab/q18-servlet-shopping-cart"
q18_html = f"""<!DOCTYPE html><html><head><title>Shopping Cart</title>{styles}</head>
<body>
    <div class="card" style="max-width: 500px;">
        <h2>Select Products</h2>
        <form action="cart" method="post">
            <div class="product-list">
                <label><input type="checkbox" name="product" value="MacBook Pro"> MacBook Pro (Rs.120,000)</label>
                <label><input type="checkbox" name="product" value="iPhone 15"> iPhone 15 (Rs.70,000)</label>
                <label><input type="checkbox" name="product" value="Sony Headphones"> Sony ANC Headphones (Rs.25,000)</label>
                <label><input type="checkbox" name="product" value="Logitech Mouse"> Logitech MX Master Mouse (Rs.8,000)</label>
            </div>
            <input type="submit" value="Add Items to Catalogue Database">
        </form>
    </div>
</body></html>"""
q18_xml = """<web-app xmlns="http://xmlns.jcp.org/xml/ns/javaee" version="3.1">
    <servlet><servlet-name>CartServlet</servlet-name><servlet-class>CartServlet</servlet-class></servlet>
    <servlet-mapping><servlet-name>CartServlet</servlet-name><url-pattern>/cart</url-pattern></servlet-mapping>
</web-app>"""
q18_java = f"""import java.io.*; import javax.servlet.*; import javax.servlet.http.*; import java.sql.*;
public class CartServlet extends HttpServlet {{
    public void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {{
        response.setContentType("text/html"); PrintWriter out = response.getWriter();
        String[] products = request.getParameterValues("product");
        
        out.println("<html><head>{styles}</head><body><div class='card'>");
        if (products == null || products.length == 0) {{
            out.println("<div class='alert error'>❌ You didn't select any products!</div>");
            out.println("<a href='index.html'>Go Back</a></div></body></html>");
            return;
        }}
        
        try {{
            Class.forName("com.mysql.cj.jdbc.Driver");
            Connection con = DriverManager.getConnection("jdbc:mysql://localhost:3306/labdb", "root", "admin");
            PreparedStatement ps = con.prepareStatement("insert into cart(product_name) values(?)");
            
            int count = 0;
            for (String p : products) {{ ps.setString(1, p); count += ps.executeUpdate(); }}
            
            out.println("<div class='alert'>✅ " + count + " items successfully synced to database.</div>");
            out.println("<ul style='text-align: left;'>");
            for (String p : products) out.println("<li>" + p + "</li>");
            out.println("</ul>");
            out.println("<a href='index.html'>Buy More</a>");
            con.close();
        }} catch(Exception e) {{
            out.println("<div class='alert error'>Database Error: " + e.getMessage() + "</div>");
        }}
        out.println("</div></body></html>");
    }}
}}"""
write_servlet(q18_path, "CartServlet", q18_html, q18_xml, q18_java)
