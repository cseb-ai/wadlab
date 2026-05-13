<%@ page import="java.util.*" %>
<!DOCTYPE html>
<html>
<head>
    <title>Cart Success</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light">

    <div class="container mt-5">
        <div class="card p-4 shadow text-center">

            <h2 class="text-success">Items Added to Cart &#10003;</h2>

            <%
                String[] items = (String[]) request.getAttribute("items");
                if (items != null) {
                    for (String item : items) {
            %>
                        <p><%= item %></p>
            <%
                    }
                }
            %>

            <h4>Total: &#8377;${total}</h4>

            <a href="index.html" class="btn btn-primary mt-3">Back</a>

        </div>
    </div>

</body>
</html>
