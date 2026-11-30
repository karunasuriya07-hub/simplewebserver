from http.server import HTTPServer, BaseHTTPRequestHandler
content = """

      
<html>
    <head>
        <title>LAP SPECIFICATION</title>
    </head>
    <body bgcolor="white">
    <h1 align="center"> FUNDAMENTALS OF WEB APPLICATION DEVELOPMENT </h1>
<h3 align="center">KARUNA SURIYA S</h3>
<h3 align="center">26018298</h3>
<table border="2" cellspacing="6" cellpadding="7" align="center">
    <caption><b><u><h1>DEVICE INFORMATION</h1></u></b></caption>
    <tr>
        <th>S.NO</th>
        <th>DEVICE TYPE</th>
        <th>INFORMATION</th>
    </tr>
    <tr>
        <th>1</th>
        <td>Devicename</td>
        <td>ACER TRAVEL LITE</td>
    </tr>
    <tr>
        <th>2</th>
        <td>processor</td>
        <td>intel i5</td>
    </tr>
    <tr>
        <th>3</th>
        <td>RAM</td>
        <td>16gb</td>
    </tr>
    <tr>
        <th>4</th>
        <td>graphics</td>
        <td>intel128</td>
    </tr>
        <tr>
            <th>5</th>
            <td>storage</td>
            <td>512GB</td>
        </tr>
</table>
</html>
  

"""
class myhandler(BaseHTTPRequestHandler):
    def do_GET(self):
        print("Client request received")
        self.send_response(200)
        self.send_header('content-type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(content.encode())
server_address = ('',8000)
httpd = HTTPServer(server_address,myhandler)
print("my own webserver is running successfully...")
httpd.serve_forever()