import os

questions = [
    "q08-java-student-crud",
    "q09-java-student-search",
    "q10-java-library-mgmt",
    "q16-servlet-login",
    "q17-servlet-registration",
    "q18-servlet-shopping-cart"
]

mysql_req = """Software Required:
1. Java Development Kit (JDK 8 or above)
2. Eclipse IDE for Enterprise Java and Web Developers
3. MySQL Community Installer (Server & Command Line Client)
4. MySQL Connector/J (.jar file for JDBC)

MySQL Installation & Setup:
1. Download MySQL Community Installer from https://dev.mysql.com/downloads/installer/
2. Run the installer and choose the "Server only" or "Developer Default" setup. Make sure "MySQL Server" and "MySQL Command Line Client" are checked.
3. During configuration, set your Root Password to: admin
4. Once installed, open "MySQL Command Line Client" from your start menu.
5. Enter your password: admin
6. Run the following command to create the database:
   CREATE DATABASE labdb;
   USE labdb;
"""

eclipse_java_run = """How to Run in Eclipse IDE:

1. Open Eclipse IDE and select your workspace.
2. Go to File -> New -> Java Project. Name it matching the lab question.
3. If prompted to create a `module-info.java` file, click "Create".
   - Open `module-info.java` and add the following line inside the module block:
     requires java.sql;
4. Right-click the `src` folder -> New -> Class. Name it exactly as the provided .java file (e.g., StudentCRUD) and copy the provided Java code into it.

Adding MySQL Connector (.jar) via Build Path:
1. Download the MySQL Connector/J (.jar) from the official MySQL website.
2. In Eclipse, right-click your Project folder -> Build Path -> Configure Build Path.
3. Go to the "Libraries" tab, select "Classpath" (or "Modulepath"), and click "Add External JARs...".
4. Select the downloaded mysql-connector-j-X.X.XX.jar file. Apply and close.

Run the Application:
- Right-click inside your Java file -> Run As -> Java Application.
"""

eclipse_servlet_run = """How to Run in Eclipse IDE (Dynamic Web Project):

1. Open Eclipse IDE For Enterprise Java and Web Developers.
2. Go to File -> New -> Dynamic Web Project. Name the project, and make sure Target runtime is set to your Apache Tomcat Server.
3. After creation, copy the HTML files into the `src/main/webapp` (or `WebContent` folder, depending on Eclipse version) directory.
4. Go to `src/main/java` -> New -> Servlet (or Class), naming it exactly as the provided Java file, and copy the code.
5. Setup the deployment descriptor (`web.xml`): Ensure it matches the provided web.xml file from my generated code.

Adding MySQL Connector (.jar):
1. Download the MySQL Connector/J (.jar) from the official MySQL website.
2. Copy the .jar file.
3. In Eclipse, navigate to `src/main/webapp/WEB-INF/lib` (or `WebContent/WEB-INF/lib`) and paste the .jar file there. This ensures Tomcat loads the driver automatically!

Run the Application:
- Right-click your Project folder -> Run As -> Run on Server. Select your Tomcat server and let the browser load the HTML forms.
"""

for q in questions:
    path = os.path.join("b:/codes/wadlab", q)
    if not os.path.exists(path):
        continue
    
    # 1. Update software-requirements.txt
    with open(os.path.join(path, "software-requirements.txt"), "w", encoding="utf-8") as f:
        f.write(mysql_req)
        
    # 2. Update how-to-run.txt
    if "servlet" in q:
        with open(os.path.join(path, "how-to-run.txt"), "w", encoding="utf-8") as f:
            f.write(eclipse_servlet_run)
    else:
        with open(os.path.join(path, "how-to-run.txt"), "w", encoding="utf-8") as f:
            f.write(eclipse_java_run)
            
    # 3. Update 'root' password to 'admin' in Java files
    for root, dirs, files in os.walk(path):
        for file in files:
            if file.endswith(".java"):
                fpath = os.path.join(root, file)
                with open(fpath, "r", encoding="utf-8") as f:
                    content = f.read()
                
                # Replace password line
                content = content.replace('PASS = "root"', 'PASS = "admin"')
                content = content.replace('"root", "root"', '"root", "admin"')
                
                with open(fpath, "w", encoding="utf-8") as f:
                    f.write(content)

print("Updated Java & Servlet questions successfully.")
