import os

q_map = {
    "q01-shopping-cart-flexgrid": "html",
    "q02-shopping-cart-bootstrap": "html",
    "q03-html-form-validation": "html",
    "q04-weather-api-graph": "html",
    "q05-arrow-functions": "html",
    "q06-weather-async-await": "html",
    "q07-promises-simulation": "html",
    "q08-java-student-crud": "java",
    "q09-java-student-search": "java",
    "q10-java-library-mgmt": "java",
    "q11-xml-dtd": "xml",
    "q12-xml-xsd": "xml",
    "q13-react-weather-chart": "react",
    "q14-react-cookies": "react",
    "q14-java-cookies": "servlet",
    "q15-react-student-mgmt": "react",
    "q16-servlet-login": "servlet",
    "q17-servlet-registration": "servlet",
    "q18-servlet-shopping-cart": "servlet"
}

theory = {
    "q01-shopping-cart-flexgrid": "CSS Flex and Grid: Flexbox offers 1D layouts (rows or columns) utilizing properties like `justify-content` and `align-items`. CSS Grid provides a 2D layout engine manipulating rows and columns mapping directly to track templates.",
    "q02-shopping-cart-bootstrap": "Bootstrap Framework: Utilizing CDN-based utility classes (e.g. `col-md`, `card`, `d-flex`) bypasses manual CSS coding to generate extremely responsive grid websites instantly.",
    "q03-html-form-validation": "DOM Manipulation and RegEx: JavaScript utilizes DOM queries (`getElementById`) to monitor HTML forms. Regular Expressions natively enforce correct email format structures.",
    "q04-weather-api-graph": "Fetch API & Data Visualization: The `fetch()` function invokes an asynchronous HTTP request to OpenWeatherMap. JSON parsed properties are dynamically drawn onto the HTML5 Canvas using Chart.js instances.",
    "q05-arrow-functions": "ES6 Mechanics: Arrow functions reduce function boilerplate scope. `map()` creates a new array by executing logic on every element. Callbacks allow asynchronous code execution stacking.",
    "q06-weather-async-await": "Async/Await API Calls: `async` functions automatically wrap return types into Promises, allowing `await` to pause execution internally. This mimics synchronous coding while eliminating Promise chain spaghetti code (Callback Hell).",
    "q07-promises-simulation": "Promises: Represent values that will resolve soon. They contain three states (Pending, Fulfilled, Rejected) and eliminate deep callback structures.",
    "q08-java-student-crud": "JDBC Architecture: Consists of Driver Managers and Connections. We utilize `PreparedStatement` bindings to natively block SQL syntax manipulation injection.",
    "q09-java-student-search": "JDBC Execution: Invoking `executeQuery` retrieves a `ResultSet` cursor, allowing Java applications to map external Database tuples into local memory models.",
    "q10-java-library-mgmt": "CRUD Business Logic: Fusing all the database commands (INSERT, SELECT, UPDATE, DELETE) inside a continuous console loop builds robust localized systems.",
    "q11-xml-dtd": "XML Validation: DTD sets strict rules describing allowable node elements and attributes enforcing structural integrity constraints via external or inline DOCTYPE signatures.",
    "q12-xml-xsd": "XML Schema Definition: An alternative to DTD. XSD enforces structure and specifically binds distinct Data Types (Integers, Decimals) allowing richer data validation.",
    "q13-react-weather-chart": "React Components & State Hooks: Mapping `useState` bindings ties dynamic visual components completely to underlying memory variables to prevent manual DOM editing.",
    "q14-react-cookies": "Browser Client Cookies: The `document.cookie` property stores limited localized payload strings which transmit implicitly back to the server upon each domain request. The NPM package `js-cookie` abstracts manipulation limits.",
    "q14-java-cookies": "Server HTTP Session Tracking: Java dynamically instantiates `javax.servlet.http.Cookie` payloads, injecting `Set-Cookie` directives onto server HTTP responses tracking user actions statelessly.",
    "q15-react-student-mgmt": "React SPA Routing: `react-router-dom` dynamically swaps React functional component renderings masking URL changes as physical page switches without demanding actual HTTP page reloads.",
    "q16-servlet-login": "Java MVC Execution: HTML inputs execute POST transactions triggering Java backend instances mapping to `web.xml` routes extending `HttpServlet` capabilities to read params and execute SQL connections securely.",
    "q17-servlet-registration": "JDBC Servlet DML: Retrieving secure HTTP POST variables via `request.getParameter()`, loading drivers natively via `Class.forName()`, and enforcing DML Database constraints.",
    "q18-servlet-shopping-cart": "Array Handling in Servlets: Iterating over `request.getParameterValues()` handles multiselect HTML Checkboxes bridging the gap to iterate backend database array inserts gracefully."
}

# Documentation definitions
base_req = """Software Required:
1. Microsoft Visual Studio Code
2. Web Browser (Google Chrome / Firefox)

Installation:
- Download VS Code from: https://code.visualstudio.com/ Download
- No extra local services are required.
"""
base_run = """How to Run:
1. Open this directory inside VS Code.
2. Direct approach: Double click the `index.html` file into your browser.
3. Live approach: Right-click `index.html` -> "Open with Live Server"
"""

java_req = """Software Required:
1. Java Development Kit (JDK 8+)
2. Eclipse IDE for Enterprise Java and Web Developers
3. MySQL Community Installer (Server & Client)
4. MySQL Connector J (.jar file)

Download Links:
- Eclipse IDE: https://www.eclipse.org/downloads/packages/
- JDK: https://adoptium.net/
- MySQL Installer: https://dev.mysql.com/downloads/installer/
- MySQL Connector J: https://dev.mysql.com/downloads/connector/j/

MySQL Installation via Community Installer:
1. Run MySQL Installer -> Select "Server only" or "Developer Default".
2. Set your MySQL root password to: admin
3. Once running, open MySQL Command Line Client, login using: admin
4. Type: CREATE DATABASE labdb;
5. Type: USE labdb;
"""

java_run = """How to Run in Eclipse IDE:
1. Open Eclipse IDE for Enterprise Java.
2. Go to File -> New -> Java Project. Name the project exactly as this folder.
3. If Eclipse prompts to create `module-info.java`, click "Create".
   - Under the module, type: `requires java.sql;`
4. Copy the `.java` files from this folder directly into the `src/` directory in Eclipse.

Attaching MySQL Data Connector:
1. Right-click your Project in Eclipse -> Build Path -> Configure Build Path.
2. Select the "Libraries" tab.
3. Click "Classpath" or "Modulepath", then click "Add External JARs...".
4. Browse to the downloaded `mysql-connector-j.jar` file and hit apply.
5. Right-click your `.java` file -> Run As -> Java Application.
"""

xml_req = """Software Required:
1. Eclipse IDE for Enterprise Java and Web Developers (Provides built-in XML tooling).

Download Links:
- Eclipse IDE: https://www.eclipse.org/downloads/packages/
"""

xml_run = """How to Run/Validate in Eclipse IDE:
1. Open Eclipse IDE.
2. Go to File -> New -> Project... -> General -> Project. Name it "XML_Lab".
3. Right-click the new project folder -> New -> File and generate the XML and DTD/XSD files, placing my code inside.
4. Ensure files are saved.
5. Right-click on the `bookstore.xml` file -> Click "Validate".
6. Eclipse will execute internal structural validation and print "The XML file is valid" as a pop-up confirmation box!
"""

react_req = """Software Required:
1. Visual Studio Code
2. Node.js with built-in npm (Node Package Manager).

Download Links:
- VS Code: https://code.visualstudio.com/
- Node.js LTS: https://nodejs.org/
"""

react_run = """How to Run React App:
1. Open this folder in your terminal or Command Prompt.
2. Type and run: npm install (This pulls the react dependencies down locally)
3. Type and run: npm start (or npm run dev)
4. Your browser will automatically boot the application!
"""

servlet_req = """Software Required:
1. Java Development Kit (JDK 8+)
2. Eclipse IDE for Enterprise Java and Web Developers
3. Apache Tomcat Server (Web Container)
4. MySQL Community Installer and MySQL Connector/J JAR

Download Links:
- Eclipse IDE: https://www.eclipse.org/downloads/packages/
- Tomcat 9+ ZIP: https://tomcat.apache.org/
- MySQL Installer: https://dev.mysql.com/downloads/installer/
- MySQL Connector J: https://dev.mysql.com/downloads/connector/j/

MySQL Backend Environment:
1. Use MySQL Installer. Set password to: admin.
2. Open MySQL Command line, login, execute: CREATE DATABASE labdb; USE labdb;
"""

servlet_run = """How to Run in Eclipse IDE (Dynamic Web Project):

This setup mandates a direct Tomcat hook inside Eclipse:

📦 After Download (IMPORTANT STEPS)
1. Extract it
Example: C:\\apache-tomcat-9

2. Add to Eclipse
Go to: Window → Preferences → Server → Runtime Environments
Click Add
Select: Apache Tomcat v9.0
Browse your extracted folder and Finish!

3. Creating the App
Go to File -> New -> Dynamic Web Project in Eclipse. Point the Target Runtime to Tomcat.
Right-click your project → Properties → Targeted Runtimes -> Check Apache Tomcat!
Dump the `.html` file inside `src/main/webapp`.
Dump the `.java` files from `WEB-INF/classes` directly into Eclipse `src/main/java`.
Copy my `web.xml` structure directly over Eclipse's.

4. Attach MySQL Driver
Copy the extracted `mysql-connector-j.jar` file.
Paste it directly into the `src/main/webapp/WEB-INF/lib` folder inside Eclipse.

Execute: Right-click Project -> Run As -> Run on Server.
"""

for d, ptype in q_map.items():
    path = os.path.join("b:/codes/wadlab", d)
    if not os.path.exists(path):
        os.makedirs(path)
        
    # Write Theory
    if d in theory:
        with open(os.path.join(path, "theory.txt"), "w", encoding="utf-8") as f:
            f.write("Theory & Concept Breakdown:\\n\\n" + theory[d] + "\\n")
            
    # Write Req and Run based on mappings
    req_txt, run_txt = "", ""
    if ptype == "html":
        req_txt, run_txt = base_req, base_run
    elif ptype == "java":
        req_txt, run_txt = java_req, java_run
    elif ptype == "xml":
        req_txt, run_txt = xml_req, xml_run
    elif ptype == "react":
        req_txt, run_txt = react_req, react_run
    elif ptype == "servlet":
        req_txt, run_txt = servlet_req, servlet_run
        
    with open(os.path.join(path, "software-requirements.txt"), "w", encoding="utf-8") as f:
        f.write(req_txt)
    with open(os.path.join(path, "how-to-run.txt"), "w", encoding="utf-8") as f:
        f.write(run_txt)
