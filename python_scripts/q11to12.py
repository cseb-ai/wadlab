import os

# Q11
path11 = "b:/codes/wadlab/q11-xml-dtd"
dtd11 = """<!ELEMENT bookstore (book+)>
<!ELEMENT book (title, author, year, price)>
<!ATTLIST book category CDATA #REQUIRED>
<!ELEMENT title (#PCDATA)>
<!ELEMENT author (#PCDATA)>
<!ELEMENT year (#PCDATA)>
<!ELEMENT price (#PCDATA)>
"""
xml11 = """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE bookstore SYSTEM "bookstore.dtd">
<bookstore>
    <book category="web-development">
        <title>HTML5 and CSS3</title>
        <author>Jon Duckett</author>
        <year>2014</year>
        <price>35.00</price>
    </book>
    <book category="programming">
        <title>Effective Java</title>
        <author>Joshua Bloch</author>
        <year>2018</year>
        <price>45.00</price>
    </book>
</bookstore>
"""
with open(f"{path11}/bookstore.dtd", "w", encoding="utf-8") as f: f.write(dtd11)
with open(f"{path11}/bookstore.xml", "w", encoding="utf-8") as f: f.write(xml11)

html11 = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>XML DTD Validator Info</title>
</head>
<body style="font-family: Arial; padding: 20px;">
    <h2>XML with DTD Validation</h2>
    <p>This folder contains <code>bookstore.xml</code> and <code>bookstore.dtd</code>.</p>
    <p>To test DTD validation locally, you can use VS Code extensions like "XML" by Red Hat, or online validators.</p>
    <a href="bookstore.xml">View XML File</a>
</body>
</html>"""
with open(f"{path11}/index.html", "w", encoding="utf-8") as f: f.write(html11)

# Q12
path12 = "b:/codes/wadlab/q12-xml-xsd"
xsd12 = """<?xml version="1.0" encoding="UTF-8"?>
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">
    <xs:element name="bookstore">
        <xs:complexType>
            <xs:sequence>
                <xs:element name="book" maxOccurs="unbounded">
                    <xs:complexType>
                        <xs:sequence>
                            <xs:element name="title" type="xs:string"/>
                            <xs:element name="author" type="xs:string"/>
                            <xs:element name="year" type="xs:integer"/>
                            <xs:element name="price" type="xs:decimal"/>
                        </xs:sequence>
                        <xs:attribute name="category" type="xs:string" use="required"/>
                    </xs:complexType>
                </xs:element>
            </xs:sequence>
        </xs:complexType>
    </xs:element>
</xs:schema>
"""
xml12 = """<?xml version="1.0" encoding="UTF-8"?>
<bookstore xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="bookstore.xsd">
    <book category="databases">
        <title>Database System Concepts</title>
        <author>Abraham Silberschatz</author>
        <year>2019</year>
        <price>60.50</price>
    </book>
    <book category="cloud">
        <title>Cloud Computing</title>
        <author>Thomas Erl</author>
        <year>2013</year>
        <price>40.00</price>
    </book>
</bookstore>
"""
with open(f"{path12}/bookstore.xsd", "w", encoding="utf-8") as f: f.write(xsd12)
with open(f"{path12}/bookstore.xml", "w", encoding="utf-8") as f: f.write(xml12)

html12 = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>XML XSD Validator Info</title>
</head>
<body style="font-family: Arial; padding: 20px;">
    <h2>XML with XSD (Schema) Validation</h2>
    <p>This folder contains <code>bookstore.xml</code> and <code>bookstore.xsd</code>.</p>
    <p>To test XSD validation locally, you can use VS Code extensions like "XML" by Red Hat, or online validators.</p>
    <a href="bookstore.xml">View XML File</a>
</body>
</html>"""
with open(f"{path12}/index.html", "w", encoding="utf-8") as f: f.write(html12)
