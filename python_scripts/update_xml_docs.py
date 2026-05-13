import os

q11_path = "b:/codes/wadlab/q11-xml-dtd"
q12_path = "b:/codes/wadlab/q12-xml-xsd"

xml_reqs = """Software Required:
1. Eclipse IDE for Enterprise Java and Web Developers (or Standard Eclipse with XML tools)

Step-by-Step Installation:
1. Since Eclipse IDE is already installed for your Java applications, you can use the exact same IDE for built-in XML validation. No extra installations are required.
"""

q11_run = """How to Run/Validate in Eclipse IDE:

1. Open Eclipse IDE and select your workspace.
2. Go to File -> New -> Project... -> General -> Project. Name it "XML_DTD_Lab".
3. Right-click the newly created project folder -> New -> File. Create a new file named `bookstore.dtd` and paste the provided DTD code into it.
4. Right-click the project folder again -> New -> File. Create a new file named `bookstore.xml` and paste the provided XML code into it.
5. Make sure both files are saved.
6. Right-click on `bookstore.xml` inside Eclipse and select **Validate**.
7. Eclipse will check the XML against the DTD. If it is correct, a pop-up and console message saying "The XML file is valid" will appear.
(Note: To demonstrate validation working to your examiner, you can intentionally delete a <title> tag, save, and Validate again to show Eclipse catching the error!)
"""

q12_run = """How to Run/Validate in Eclipse IDE:

1. Open Eclipse IDE and select your workspace.
2. Go to File -> New -> Project... -> General -> Project. Name it "XML_XSD_Lab".
3. Right-click the newly created project folder -> New -> File. Create a new file named `bookstore.xsd` and paste the provided XSD schema code into it.
4. Right-click the project folder again -> New -> File. Create a new file named `bookstore.xml` and paste the provided XML code into it.
5. Make sure both files are saved.
6. Right-click on `bookstore.xml` inside Eclipse and select **Validate**.
7. Eclipse will strictly check the XML against the XSD schema definitions. If it is correct, a pop-up saying "The XML file is valid" will appear.
"""

if os.path.exists(q11_path):
    with open(os.path.join(q11_path, "software-requirements.txt"), "w", encoding="utf-8") as f: f.write(xml_reqs)
    with open(os.path.join(q11_path, "how-to-run.txt"), "w", encoding="utf-8") as f: f.write(q11_run)

if os.path.exists(q12_path):
    with open(os.path.join(q12_path, "software-requirements.txt"), "w", encoding="utf-8") as f: f.write(xml_reqs)
    with open(os.path.join(q12_path, "how-to-run.txt"), "w", encoding="utf-8") as f: f.write(q12_run)
