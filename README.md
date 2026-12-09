# Experiment 01 — Simple Webserver

**Course** 19AI414 Fundamentals of Web Application Development

## Aim

Serve an HTML page from a Python web server and display examples from the four layers of the TCP/IP protocol suite.

## Run locally

From this folder, open a terminal and run the command below with your name and register number. The server uses Python 3's standard library.

```powershell
python server.py --name "Your Name" --register-number "Your Register Number"
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) to see the page. Press **Ctrl+C** in the terminal to stop the server. If another application is using port 8000, add `--port 8002` and open [http://127.0.0.1:8002/](http://127.0.0.1:8002/).

## Program and output

- [server.py](server.py) starts the HTTP server and supplies the student details to the page.
- [index.html](index.html) defines the HTML page and protocol table.
- [output.html](output.html) is the HTML response captured from a test run with demo details. Open it in a browser to view the sample.

The server returned HTTP 200 for the page and HTTP 404 for an unknown route. The test confirmed all four layers and both student fields in the response.

## Reference

[RFC 1122 — Requirements for Internet Hosts, Communication Layers](https://www.rfc-editor.org/rfc/rfc1122.html)
