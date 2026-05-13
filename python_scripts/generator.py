import os
import shutil

projects = [
    ("shopping-cart-app", "html"),
    ("shopping-cart-bootstrap", "html"),
    ("shopping-cart-validation", "html"),
    ("weather-app", "html"),
    ("q05-arrow-functions", "html"),
    ("q06-weather-async-await", "html"),
    ("q07-promises-simulation", "html"),
    ("q08-java-student-crud", "java-console"),
    ("q09-java-student-search", "java-console"),
    ("q10-java-library-mgmt", "java-console"),
    ("q11-xml-dtd", "html"),
    ("q12-xml-xsd", "html"),
    ("q13-react-weather-chart", "react"),
    ("q14-react-cookies", "react"),
    ("q15-react-student-mgmt", "react"),
    ("q16-servlet-login", "java-servlet"),
    ("q17-servlet-registration", "java-servlet"),
    ("q18-servlet-shopping-cart", "java-servlet"),
]

for name, ptype in projects:
    if not os.path.exists(name):
        os.makedirs(name)
    
    # Software requirements
    if ptype == "html":
        reqs = """Software Required:
1. Visual Studio Code (or any text editor)
2. A modern Web Browser (e.g., Google Chrome, Mozilla Firefox)

Step-by-Step Installation:
1. Download VS Code: Go to https://code.visualstudio.com/ and download the installer for Windows.
2. Run the installer and follow the prompt instructions to complete the setup.
3. Download Google Chrome: Go to https://www.google.com/chrome/ and install the latest version.
4. Optional: In VS Code, install the "Live Server" extension for easier execution.
"""
        run_txt = """How to Run:
1. Simply double-click the `index.html` file to open it in your default web browser.
2. Alternatively, open this folder in VS Code, right-click `index.html`, and select "Open with Live Server" (if the extension is installed).
"""
        bat = """@echo off
echo Opening index.html in default browser...
start index.html
pause
"""
    elif ptype == "java-console":
        reqs = """Software Required:
1. Java Development Kit (JDK 8 or above)
2. MySQL Server (optional for some standalones, but required if JDBC is used)
3. IDE like VS Code, Eclipse, or IntelliJ

Step-by-Step Installation:
1. Download JDK: Go to https://adoptium.net/ and download the latest JDK installer for Windows.
2. Install JDK: Run the installer.
3. Set Environment Variable: Make sure JAVA_HOME is set and `%JAVA_HOME%\bin` is added to your PATH. Verify by running `java -version` and `javac -version` in command prompt.
"""
        run_txt = """How to Run:
1. Open a Command Prompt in this folder.
2. Compile the Java file by typing: `javac Main.java` (replace Main with the actual file name).
3. Run the compiled Java class by typing: `java Main`.
"""
        bat = """@echo off
echo Compiling Java code...
javac *.java
if %errorlevel% neq 0 (
  echo Compilation failed. Please check the code for errors.
  pause
  exit /b
)
echo Compilation successful. Running application...
java Main
pause
"""
    elif ptype == "react":
        reqs = """Software Required:
1. Node.js (v14 or above)
2. npm (Node Package Manager - comes pre-installed with Node.js)
3. Visual Studio Code

Step-by-Step Installation:
1. Download Node.js: Go to https://nodejs.org/ and download the LTS installer for Windows.
2. Install Node.js: Run the installer and accept default selections.
3. Verify Installation: Open a new terminal and type `node -v` and `npm -v`. Both should display version numbers.
"""
        run_txt = """How to Run:
1. Open a Command Prompt or VS Code Terminal in this folder.
2. Install project dependencies by running: `npm install`
3. Start the development server by running: `npm start`
4. The application will open automatically in your browser at http://localhost:3000
"""
        bat = """@echo off
echo Setting up React Project...
IF NOT EXIST node_modules (
  echo node_modules not found. Running npm install...
  npm install
)
echo Starting React Development Server...
npm start
pause
"""
    elif ptype == "java-servlet":
        reqs = """Software Required:
1. Java Development Kit (JDK)
2. Apache Tomcat (v9 or above)
3. MySQL Database Server
4. Eclipse IDE for Enterprise Java / VS Code with Java extensions

Step-by-Step Installation:
1. Install JDK as explained in standard Java setup.
2. Download Apache Tomcat: Go to https://tomcat.apache.org/ and download the Windows ZIP version.
3. Extract Tomcat setup to a folder (e.g., C:\\Tomcat).
4. Download and Install MySQL Database: Go to https://dev.mysql.com/downloads/installer/ and follow setup. Set root password to something memorable.
"""
        run_txt = """How to Run:
1. Ensure MySQL server is running and necessary databases/tables are created.
2. Compile the servlet java files and place the `.class` files in the `WEB-INF/classes` folder.
3. Copy the entire project folder to Tomcat's `webapps` directory.
4. Start Tomcat using `<TOMCAT_DIR>\\bin\\startup.bat`.
5. Access the application in browser at: `http://localhost:8080/{FolderName}/index.html`
"""
        bat = """@echo off
echo Java Servlets require Apache Tomcat to run.
echo Please refer to how-to-run.txt for deployment instructions.
echo If Tomcat and paths are correctly configured, you may deploy and run manually.
pause
"""
    
    with open(os.path.join(name, "software-requirements.txt"), "w") as f:
        f.write(reqs)
    with open(os.path.join(name, "how-to-run.txt"), "w") as f:
        f.write(run_txt)
    with open(os.path.join(name, "run.bat"), "w") as f:
        f.write(bat)
