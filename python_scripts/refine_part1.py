import os

# --- 1. DETAILED THEORY MAPPINGS ---
theories = {
    "q01-shopping-cart-flexgrid": "Theory: CSS Flexbox & Grid\n\nWhat it is: CSS Flexbox and Grid are fundamental layout engines built into modern web browsers.\n\nWhy we use it: Before Flex and Grid, developers had to use difficult 'float' attributes or HTML tables. Flexbox is designed for 1-Dimensional layouts (aligning items in a single row or column), while Grid is designed for complex 2-Dimensional layouts (rows AND columns simultaneously).\n\nHow it works: We define a parent container as `display: flex` or `display: grid`. The browser then automatically calculates the available screen space, allowing internal elements to stretch, shrink, or wrap dynamically based on properties like `justify-content` or `grid-template-columns`.",
    "q02-shopping-cart-bootstrap": "Theory: Bootstrap Framework\n\nWhat it is: Bootstrap is a widely popular, open-source CSS framework originally created by Twitter.\n\nWhy we use it: Instead of manually writing hundreds of lines of complex CSS (like we did in Question 1), Bootstrap provides pre-written utility classes. This saves immense amounts of time and guarantees perfect mobile responsiveness out-of-the-box.\n\nHow it works: We link the Bootstrap CDN in our HTML `<head>`. Then, we simply add classes to our tags. For example, assigning `class='container'` centers the content, and using the 12-column grid system (`class='col-md-6'`) automatically decides how wide cards should be on laptops versus cell phones.",
    "q03-html-form-validation": "Theory: Client-Side DOM Validation\n\nWhat it is: Client-Side validation is the process of using JavaScript inside the browser to block users from submitting bad data (like missing passwords or invalid emails).\n\nWhy we use it: Validating data strictly on the user's browser saves server bandwidth. If we didn't validate locally, the server would have to process every bad request, causing lag and database errors.\n\nHow it works: JavaScript utilizes DOM Manipulation (`document.getElementById()`) to hook into HTML elements. We then write 'Regular Expressions' (RegEx), which are specialized patterns that analyze strings. For example, an email RegEx mathematically verifies the presence of an '@' symbol and a '.com'. If validation fails, JavaScript prevents the 'submit' action.",
    "q04-weather-api-graph": "Theory: Consuming REST APIs & Data Visualization\n\nWhat it is: REST APIs allow frontend websites to request real-time data from external remote servers (like OpenWeatherMap).\n\nWhy we use it: You cannot calculate weather or stock data locally. You must connect to central mainframes. Secondly, raw data (JSON strings) is ugly and hard to read, which is why we utilize libraries like Chart.js to draw it nicely.\n\nHow it works: We execute the JavaScript `fetch()` method. The browser opens a network request over HTTP to the API endpoint. We capture the returned JSON object, extract physical values (temperature, humidity), and feed them into a Chart.js Engine which physically paints a dynamic bar graph onto an HTML5 Canvas element.",
    "q05-arrow-functions": "Theory: ES6 Arrow Functions & Arrays\n\nWhat it is: Arrow Functions (`() => {}`) are a shorter, cleaner syntax for writing standard JavaScript functions, introduced in ECMAScript 6 (ES6).\n\nWhy we use it: They eliminate messy `function` keywords and implicitly bind the local context (the 'this' keyword), reducing bugs in massive codebases.\n\nHow it works: In this lab, we utilize the array `.map()` method. Instead of writing a manual `for` loop to iterate over an array, `.map()` accepts our Arrow Function as an argument (a Callback). It fires the arrow function against every element invisibly, generating a perfectly transformed new array in one line of code.",
    "q06-weather-async-await": "Theory: Asynchronous Data Polling\n\nWhat it is: `async` and `await` are modern JavaScript keywords that command the browser execution engine to physically pause and wait for external network requests before continuing.\n\nWhy we use it: JavaScript natively executes code synchronously (line by line). If a network request takes 3 seconds, old JavaScript would freeze the entire visual interface. `async` prevents freezing.\n\nHow it works: We declare our function as `async`. When we execute `await fetch()`, the system fires the network request in a background thread while keeping the website responsive. We wrap this in `try {} catch {}` logic, allowing us to gracefully capture 404 network errors without crashing the entire website.",
    "q07-promises-simulation": "Theory: JavaScript Promise Mechanics\n\nWhat it is: A Promise is a specialized JavaScript object representing the eventual completion (or failure) of an asynchronous operation.\n\nWhy we use it: Before Promises existed, developers used 'Callbacks' inside Callbacks inside Callbacks, creating an unreadable spaghetti-code nightmare known as 'Callback Hell'. Promises flatten execution out cleanly.\n\nHow it works: A Promise rests in a 'Pending' state. Once the background process finishes, you invoke either `resolve(data)` or `reject(error)`. We then chain actions onto the result using `.then()` for successes and `.catch()` for errors, building reliable, fail-safe logic pathways.",
    "q08-java-student-crud": "Theory: Core Java Database Connectivity (JDBC)\n\nWhat it is: JDBC is a native Java API mechanism that establishes standardized, secure pipelines bridging Java local memory and relational database engines (like MySQL).\n\nWhy we use it: Java applications are stateless. Whenever you close a Java program, all variables die. We must offload critical payloads to permanent hard-disk SQL engines to ensure data survives reboots.\n\nHow it works: We register the MySQL Driver via `Class.forName()`. We generate a secure bridge using `DriverManager.getConnection()`. We load DML constructs (Data Manipulation Language) natively using `PreparedStatement`. Prepared Statements physically blockade and sanitize incoming strings, completely neutralizing malicious SQL Injection hacking attempts.",
    "q09-java-student-search": "Theory: Relational Data Processing\n\nWhat it is: Extracting, querying, and parsing relational MySQL tuples natively back into local Java runtime variables.\n\nWhy we use it: Databases store raw byte arrays. Our Java backend is responsible for fetching those raw arrays and mapping them into logical Entity classes so we can perform business logic calculations on them.\n\nHow it works: We execute an SQL `SELECT` instruction. The database responds by handing Java a `ResultSet` cursor. We use `rs.next()` to iterate through the external tuples row by row, executing extraction methods like `rs.getString()` to pull SQL varchars into Java string objects securely.",
    "q10-java-library-mgmt": "Theory: Full CRUD Architecture Integration\n\nWhat it is: CRUD stands for Create, Read, Update, and Delete. It is the core functional architectural pattern representing over 90% of all modern enterprise software.\n\nWhy we use it: Fusing all 4 core database operations into a single cohesive Java Console loop allows administrators to fully manage institutional properties without direct SQL access.\n\nHow it works: We utilize an infinite `while` loop hooked to a Java `Scanner`. We prompt the librarian to input numeric options. We deploy a `switch` statement that reroutes the librarian into distinct JDBC operational bridges. Every bridge executes a distinct prepared SQL command, achieving total autonomous library database manipulation.",
    "q11-xml-dtd": "Theory: Extensible Markup Language & DTD\n\nWhat it is: XML is a hardware-agnostic markup language designed to structure payloads for transmission across disparate systems. DTD (Document Type Definition) establishes a legal contract specifying how the XML is allowed to be structured.\n\nWhy we use it: If an Android app asks a Python server for data, they need a universal language to communicate. XML solves this. DTD solves the parsing issue: it stops apps from crashing by catching malformed xml packets before they enter the core system.\n\nHow it works: An XML file is essentially just nodes and text. By linking a DTD payload (internally inside DOCTYPE, or externally linked via files), the Eclipse parsing engine physically scans the incoming tree structure and ensures every single node matches the legal contractual sequence definitions precisely.",
    "q12-xml-xsd": "Theory: XML Schema Definitions (XSD)\n\nWhat it is: XSD acts identically to DTD, but is infinitely more capable because it provides 'Strong Typing' enforcement.\n\nWhy we use it: DTD only understands raw text (PCDATA). It cannot tell the difference between '100' and 'Apples'. XSD brings database-level architectural constraints (Integers, Decimals, Dates, Mandatory bounds) natively to XML trees.\n\nHow it works: We link the local XML to an external (or inline) Schema namespace via `xmlns:xs`. When the parser executes, it explicitly binds types to nodes. If a `<price>` tag demands an `xs:decimal`, and a user accidentally types text into the tag, the parser throws a hard schema violation block, protecting external downstream systems from corruption.",
    "q13-react-weather-chart": "Theory: Declarative DOM & State Hooks\n\nWhat it is: React is a powerful UI Javascript library prioritizing Declarative DOM manipulation mapped directly to reactive state variables.\n\nWhy we use it: Standard HTML/JS forces you to manually select tags and rewrite them (document.getElementById). When websites get huge, this breaks. React allows you to write HTML seamlessly fused directly into logic (JSX), updating the screen entirely automatically.\n\nHow it works: We deploy the `useState()` Hook. Whenever the weather API returns new temperature packets, we update the React State variable. The React Core Engine detects this change and autonomously repaints the visual Chart module on the screen without demanding hard page reloads from the developer.",
    "q14-react-cookies": "Theory: Client-Side Stateless Persistence\n\nWhat it is: Cookies operate as 4KB localized storage strings injected natively directly into the user's local web browser cache.\n\nWhy we use it: HTTP protocols are strictly 'stateless'. Servers instantly forget who you are every time you click a new link. Cookies fix this by physically forcing your browser to memorize temporary keys and automatically re-transmit them back to the server upon every request.\n\nHow it works: Instead of manually parsing the messy `document.cookie` raw string inside JavaScript, we use modular Node abstractions like the `js-cookie` package. This enables us to natively `.set()` and `.get()` cookies exactly like standard runtime variables on the client side.",
    "q14-java-cookies": "Theory: Server-Side State Tracking via Servlet Containers\n\nWhat it is: Unlike the Client executing JS to write a cookie, this utilizes the Java Runtime Environment Backend (Apache Tomcat) to manufacture HTTP Headers containing explicit instructions commanding the user's browser to store tracking data.\n\nWhy we use it: Allowing frontend JS to write sensitive cookies is dangerous. Generating cookies securely on the backend ensures sensitive payloads aren't injected maliciously by client-side browser extensions.\n\nHow it works: The Servlet captures an HTTP POST Request. We instantiate the powerful `javax.servlet.http.Cookie` object in Java local memory. We manipulate caching bounds via `MaxAge`. We finally append it into the `HttpServletResponse` output stream, delivering it seamlessly back across the internet into the user's native device.",
    "q15-react-student-mgmt": "Theory: Single Page Application (SPA) Routing Architectures\n\nWhat it is: A mechanism where an entire website lives statically on one single unmoving HTML page, but utilizes specialized Javascript engines to simulate multi-page architecture.\n\nWhy we use it: Loading physical `.html` pages across the network takes significant time, forcing the screen to blink white. An SPA prevents that blink, making websites feel instantly snappy like a localized mobile application.\n\nHow it works: We completely decouple the UI by separating modules into distinct `.jsx` component files. We deploy `react-router-dom` in the root engine. The user clicks a `<Link>` component. The Router intercepts the URL change command, prevents the browser from actually requesting a new page from the server, and instead hot-swaps the physical UI components currently resting cleanly inside the internal DOM memory.",
    "q16-servlet-login": "Theory: Enterprise Java Backend Abstraction (MVC)\n\nWhat it is: Java Servlets are standardized Java classes that expand the native capabilities of Enterprise Servers (like Apache Tomcat), enabling raw Java code to intercept HTTP internet traffic natively.\n\nWhy we use it: HTML is static; it cannot talk to MySQL databases. Node.js works, but Java Servlet multithreading algorithms provide vastly superior raw computation processing power specifically designed to handle enterprise workloads with zero memory leaks.\n\nHow it works: The User interacts with standard HTML Client forms. Submitting the browser Form executes an HTTP POST Request aimed centrally at Tomcat over port 8080. Tomcat analyzes the URL, maps it dynamically inside `web.xml`, and forwards the raw internet payload directly into your `.java` class context. We parse parameters securely, bridge JDBC to MySQL, authenticate, and flush `out.println` string responses natively back generating secure custom HTML dynamically over the wire.",
    "q17-servlet-registration": "Theory: Secure Data Encapsulation & DML Flow\n\nWhat it is: Orchestrating the ingestion of sensitive raw user input from public-facing endpoints through hardened Java internal logical verification loops before resting permanently in Relational instances.\n\nWhy we use it: Unrestricted raw API inserts always result in corrupted tuples. Using Java Servlets provides the ultimate middle-man layer, physically shielding the core database schema behind an ironclad logical application barrier.\n\nHow it works: The HttpServlet intercepts the external string arrays via `request.getParameter()`. Java natively constructs robust JDBC connection matrices utilizing Localhost paths. Utilizing PreparedStatement bindings isolates payload data from SQL compilation mechanisms, blocking SQL injections. Using `executeUpdate()`, Java enforces the persistence transaction, validating integer counts before dynamically generating and transmitting verified completion statuses.",
    "q18-servlet-shopping-cart": "Theory: Multi-Dimensional Array Processing via Remote Data Handling\n\nWhat it is: Engineering HTTP backend interfaces capable of handling multi-variable unchecked arrays seamlessly through Servlet mapping parameters instead of standard linear single-string structures.\n\nWhy we use it: E-Commerce platforms present massive dynamic grids of checkboxes. A standard `.getParameter()` immediately crashes when receiving multiple variable collisions tied to identical generic entity names. We demand a logical iterator capable of aggregating dynamic sizes.\n\nHow it works: Instead of fetching a singular String, the Servlet invokes `request.getParameterValues(\"product\")`, natively extracting the exact collision bundle originating from the unified HTML checkbox tags. It transforms the incoming packet directly into an indexed Java String Array. Java deploys a localized `for-each` operational loop securely traversing the isolated array contents, systematically executing autonomous rapid-fire DML INSERT logic statements sequentially into the downstream SQL catalogue engine."
}

# Apply exactly to the folders
for folder, t_content in theories.items():
    p = os.path.join("b:/codes/wadlab", folder, "theory.txt")
    if os.path.exists(p):
        with open(p, "w", encoding="utf-8") as f:
            f.write(t_content)

# --- 2. UPDATE HOW-TO-RUN FOR SERVLETS ---
servlet_run = """How to Run in Eclipse IDE (Dynamic Web Project):

Please follow these crucial steps mapping to the `.zip` files resting in the root of your wadlab folder!

📦 Step 1: Extract Infrastructure
1. Go to the root of your `wadlab` folder. You will see `apache-tomcat-9.0.117-windows-x64.zip` and `mysql-connector-j-9.6.0.zip`.
2. Right-click both `.zip` files and extract them directly there into standard folders!

⚙️ Step 2: Configure Tomcat Web Server into Eclipse
1. Open Eclipse IDE For Enterprise Java and Web Developers.
2. Go to: Window → Preferences → Server → Runtime Environments
3. Click "Add", Select "Apache Tomcat v9.0", click Next.
4. Browse to the extracted `apache-tomcat-9.0` folder and click Finish.

📝 Step 3: Map the Dynamic Web Project
1. Go to File -> New -> Dynamic Web Project. Name it and point "Target Runtime" to Apache Tomcat.
2. Right-click your Project → Properties → Targeted Runtimes -> Check Apache Tomcat!
3. Copy the `.html` files from this folder directly into `src/main/webapp` in Eclipse.
4. Copy the `.java` files directly into `src/main/java`.
5. Copy my provided `web.xml` structure directly over Eclipse's.

🔗 Step 4: Attach MySQL Connector
1. Open the extracted `mysql-connector-j-9.6.0` folder. Copy the inner `.jar` file!
2. Paste it directly into the `src/main/webapp/WEB-INF/lib` folder inside your Eclipse project space!

🚀 Execute
Ensure your MySQL Database (`labdb`) is running.
Right-click Project -> Run As -> Run on Server -> Select Tomcat -> Hit Finish!
"""

s_folders = ["q14-java-cookies", "q16-servlet-login", "q17-servlet-registration", "q18-servlet-shopping-cart"]
for fld in s_folders:
    with open(os.path.join("b:/codes/wadlab", fld, "how-to-run.txt"), "w", encoding="utf-8") as f:
        f.write(servlet_run)

# --- 3. REWRITE SERVLETS USING BOOTSTRAP (Massive simplification) ---
def rewrite_servlet(path, name, html, java_code):
    classes_dir = os.path.join(path, "WEB-INF", "classes")
    with open(os.path.join(path, "index.html"), "w", encoding="utf-8") as f: f.write(html)
    with open(os.path.join(classes_dir, f"{name}.java"), "w", encoding="utf-8") as f: f.write(java_code)

b_meta = """<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">"""

# Q14 Cookie
q14_html = f"""<!DOCTYPE html><html><head><title>Cookies</title>{b_meta}</head>
<body class="bg-light d-flex justify-content-center align-items-center vh-100">
    <div class="card p-4 shadow text-center" style="width: 350px;">
        <h3 class="mb-4 text-primary">Servlet Cookies</h3>
        <form action="cookie" method="post">
            <input type="text" name="username" class="form-control mb-3" placeholder="Enter Name" required>
            <button type="submit" class="btn btn-primary w-100 fw-bold">Set Cookie</button>
        </form>
    </div>
</body></html>"""

q14_java = f"""import java.io.*; import javax.servlet.*; import javax.servlet.http.*;
public class CookieServlet extends HttpServlet {{
    public void doPost(HttpServletRequest req, HttpServletResponse res) throws IOException {{
        String name = req.getParameter("username");
        Cookie c = new Cookie("user_session", name); c.setMaxAge(86400); res.addCookie(c);
        res.setContentType("text/html"); PrintWriter o = res.getWriter();
        o.println("<html><head>{b_meta}</head><body class='bg-light d-flex justify-content-center mt-5'>");
        o.println("<div class='card p-5 shadow text-center'><div class='alert alert-success fw-bold'>Cookie Injected!</div>");
        o.println("<h4 class='text-dark'>Value: " + name + "</h4><a href='index.html' class='btn btn-outline-primary mt-3'>Back</a></div></body></html>");
    }}
}}"""
rewrite_servlet("b:/codes/wadlab/q14-java-cookies", "CookieServlet", q14_html, q14_java)

# Q16 Login
q16_html = f"""<!DOCTYPE html><html><head><title>Login</title>{b_meta}</head>
<body class="bg-light d-flex justify-content-center align-items-center vh-100">
    <div class="card p-4 shadow" style="width: 350px;">
        <h3 class="mb-4 text-primary text-center">Secure Login</h3>
        <form action="login" method="post">
            <input type="text" name="uname" class="form-control mb-3" placeholder="Username" required>
            <input type="password" name="pass" class="form-control mb-3" placeholder="Password" required>
            <button type="submit" class="btn btn-primary w-100 fw-bold">Login</button>
        </form>
    </div>
</body></html>"""

q16_java = f"""import java.io.*; import javax.servlet.*; import javax.servlet.http.*; import java.sql.*;
public class LoginServlet extends HttpServlet {{
    public void doPost(HttpServletRequest req, HttpServletResponse res) throws IOException {{
        res.setContentType("text/html"); PrintWriter o = res.getWriter();
        o.println("<html><head>{b_meta}</head><body class='bg-light d-flex justify-content-center mt-5'><div class='card p-5 shadow text-center'>");
        try {{
            Class.forName("com.mysql.cj.jdbc.Driver"); Connection con = DriverManager.getConnection("jdbc:mysql://localhost:3306/labdb", "root", "admin");
            PreparedStatement ps = con.prepareStatement("select * from users where username=? and password=?");
            ps.setString(1, req.getParameter("uname")); ps.setString(2, req.getParameter("pass"));
            if(ps.executeQuery().next()) o.println("<h3 class='text-success'>Welcome " + req.getParameter("uname") + "!</h3>");
            else o.println("<h3 class='text-danger'>Invalid Credentials</h3><a href='index.html' class='btn btn-danger mt-3'>Retry</a>");
            con.close();
        }} catch(Exception e) {{ o.println("<div class='alert alert-danger'>" + e.getMessage() + "</div>"); }}
        o.println("</div></body></html>");
    }}
}}"""
rewrite_servlet("b:/codes/wadlab/q16-servlet-login", "LoginServlet", q16_html, q16_java)

# Q17 Register
q17_html = f"""<!DOCTYPE html><html><head><title>Register</title>{b_meta}</head>
<body class="bg-light d-flex justify-content-center align-items-center vh-100">
    <div class="card p-4 shadow" style="width: 400px;">
        <h3 class="mb-4 text-success text-center">New Registration</h3>
        <form action="register" method="post">
            <input type="text" name="name" class="form-control mb-3" placeholder="Full Name" required>
            <input type="email" name="email" class="form-control mb-3" placeholder="Email" required>
            <input type="text" name="uname" class="form-control mb-3" placeholder="Username" required>
            <input type="password" name="pass" class="form-control mb-3" placeholder="Password" required>
            <button type="submit" class="btn btn-success w-100 fw-bold">Sign Up</button>
        </form>
    </div>
</body></html>"""

q17_java = f"""import java.io.*; import javax.servlet.*; import javax.servlet.http.*; import java.sql.*;
public class RegisterServlet extends HttpServlet {{
    public void doPost(HttpServletRequest req, HttpServletResponse res) throws IOException {{
        res.setContentType("text/html"); PrintWriter o = res.getWriter();
        o.println("<html><head>{b_meta}</head><body class='bg-light d-flex justify-content-center mt-5'><div class='card p-5 shadow text-center'>");
        try {{
            Class.forName("com.mysql.cj.jdbc.Driver"); Connection con = DriverManager.getConnection("jdbc:mysql://localhost:3306/labdb", "root", "admin");
            PreparedStatement ps = con.prepareStatement("insert into users(name,email,username,password) values(?,?,?,?)");
            ps.setString(1, req.getParameter("name")); ps.setString(2, req.getParameter("email")); 
            ps.setString(3, req.getParameter("uname")); ps.setString(4, req.getParameter("pass"));
            if(ps.executeUpdate() > 0) o.println("<h3 class='text-success'>Welcome " + req.getParameter("uname") + "! Registration Successful.</h3>");
            else o.println("<h3 class='text-danger'>Registration Failed.</h3>");
            o.println("<a href='index.html' class='btn btn-outline-success mt-3'>Back</a>"); con.close();
        }} catch(Exception e) {{ o.println("<div class='alert alert-danger'>" + e.getMessage() + "</div>"); }}
        o.println("</div></body></html>");
    }}
}}"""
rewrite_servlet("b:/codes/wadlab/q17-servlet-registration", "RegisterServlet", q17_html, q17_java)

# Q18 Cart
q18_html = f"""<!DOCTYPE html><html><head><title>Shopping Cart</title>{b_meta}</head>
<body class="bg-light d-flex justify-content-center align-items-center vh-100">
    <div class="card p-4 shadow" style="width: 450px;">
        <h3 class="mb-4 text-primary text-center">Tech Store</h3>
        <form action="cart" method="post">
            <div class="form-check mb-2"><input class="form-check-input" type="checkbox" name="product" value="MacBook Pro"><label class="form-check-label">MacBook Pro ($1200)</label></div>
            <div class="form-check mb-2"><input class="form-check-input" type="checkbox" name="product" value="iPhone 15"><label class="form-check-label">iPhone 15 ($900)</label></div>
            <div class="form-check mb-2"><input class="form-check-input" type="checkbox" name="product" value="AirPods"><label class="form-check-label">AirPods ($200)</label></div>
            <div class="form-check mb-4"><input class="form-check-input" type="checkbox" name="product" value="iPad Air"><label class="form-check-label">iPad Air ($600)</label></div>
            <button type="submit" class="btn btn-primary w-100 fw-bold">Add to SQL Catalogue</button>
        </form>
    </div>
</body></html>"""

q18_java = f"""import java.io.*; import javax.servlet.*; import javax.servlet.http.*; import java.sql.*;
public class CartServlet extends HttpServlet {{
    public void doPost(HttpServletRequest req, HttpServletResponse res) throws IOException {{
        res.setContentType("text/html"); PrintWriter o = res.getWriter(); String[] p = req.getParameterValues("product");
        o.println("<html><head>{b_meta}</head><body class='bg-light d-flex justify-content-center mt-5'><div class='card p-5 shadow text-center'>");
        if(p == null) {{ o.println("<h3 class='text-danger'>No items selected!</h3><a href='index.html' class='btn btn-danger mt-3'>Back</a></div></body></html>"); return; }}
        try {{
            Class.forName("com.mysql.cj.jdbc.Driver"); Connection con = DriverManager.getConnection("jdbc:mysql://localhost:3306/labdb", "root", "admin");
            PreparedStatement ps = con.prepareStatement("insert into cart(product_name) values(?)");
            int c = 0; for(String prod : p) {{ ps.setString(1, prod); c+=ps.executeUpdate(); }}
            o.println("<h3 class='text-success'>" + c + " Items Added Successfully!</h3><ul class='list-group mt-3'>");
            for(String prod : p) o.println("<li class='list-group-item'>" + prod + "</li>");
            o.println("</ul><a href='index.html' class='btn btn-outline-primary mt-3'>Buy More</a>"); con.close();
        }} catch(Exception e) {{ o.println("<div class='alert alert-danger'>" + e.getMessage() + "</div>"); }}
        o.println("</div></body></html>");
    }}
}}"""
rewrite_servlet("b:/codes/wadlab/q18-servlet-shopping-cart", "CartServlet", q18_html, q18_java)

print("SUCCESS")
