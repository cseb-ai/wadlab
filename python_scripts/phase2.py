import os

q11_path = "b:/codes/wadlab/q11-xml-dtd"
q12_path = "b:/codes/wadlab/q12-xml-xsd"

q11_internal = """<?xml version="1.0" encoding="UTF-8"?>
<!-- INTERNAL DTD DEFINITION -->
<!DOCTYPE bookstore [
  <!ELEMENT bookstore (book+)>
  <!ELEMENT book (title, author, year, price)>
  <!ATTLIST book category CDATA #REQUIRED>
  <!ELEMENT title (#PCDATA)>
  <!ELEMENT author (#PCDATA)>
  <!ELEMENT year (#PCDATA)>
  <!ELEMENT price (#PCDATA)>
]>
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

q12_internal = """<?xml version="1.0" encoding="UTF-8"?>
<!-- XML WITH INTERNAL INLINE XSD SCHEMA DEFINITION -->
<root xmlns:xs="http://www.w3.org/2001/XMLSchema">
    <xs:schema>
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

    <!-- ACTUAL DATA -->
    <bookstore>
        <book category="databases">
            <title>Database System Concepts</title>
            <author>Abraham Silberschatz</author>
            <year>2019</year>
            <price>60.50</price>
        </book>
    </bookstore>
</root>
"""

with open(os.path.join(q11_path, "bookstore-internal.xml"), "w") as f: f.write(q11_internal)
with open(os.path.join(q12_path, "bookstore-internal.xml"), "w") as f: f.write(q12_internal)

# Update HTML files to reflect these
q11_html = """<!DOCTYPE html>
<html><body>
<h2>XML DTD Validation Lab</h2>
<p><a href="bookstore.xml">1. View XML with External DTD</a></p>
<p><a href="bookstore-internal.xml">2. View XML with Internal DTD</a></p>
</body></html>"""
with open(os.path.join(q11_path, "index.html"), "w") as f: f.write(q11_html)

q12_html = """<!DOCTYPE html>
<html><body>
<h2>XML XSD Validation Lab</h2>
<p><a href="bookstore.xml">1. View XML with External XSD Schema</a></p>
<p><a href="bookstore-internal.xml">2. View XML with Internal Inline Schema</a></p>
</body></html>"""
with open(os.path.join(q12_path, "index.html"), "w") as f: f.write(q12_html)
