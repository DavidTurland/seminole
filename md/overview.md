# Overview

## About Seminole



Unlike a traditional web server, Seminole does not require a file
system. Instead, objects derived from the
HttpdHandler class lay claim to various
portions of the URL space. When a request comes
in, Seminole finds the appropriate handler and dispatches the
request to it. A default handler class,
HttpdFileHandler, is provided for serving up
files from a filesystem abstraction. In addition, both a native
ROM filesystem and an abstraction to a POSIX file system
are included for more traditional web serving.
This default framework is suitable for testing and development purposes on
POSIX-oriented systems such as UNIX, or for production use on embedded
operating systems providing such a file system interface.



When Seminole is started, an instance of the class
Httpd is created for each configured port
(selective binding to a particular address is not yet supported--
connections received on any interface will be accepted). For each
possible URL prefix, a derivative of the
abstract base class HttpdHandler is inserted
into a list within Httpd. Therefore,
Httpd is a container for one or more
HttpdHandler instances.



When an incoming request is made, the Seminole instance will create a new
thread (depending on the services provided by the host platform,
task or job may be the appropriate
concept) to process the request. The request handler will then create
a new instance of HttpdRequest.



HttpdRequest will read in the
HTTP request and MIME headers
and perform some basic parsing. Most of the request processing
centers around calling methods provided by the
HttpdRequest class.



The handler code in Httpd will then call
each of the registered HttpdHandlers in
series giving them the URL and checking to see
if they want it. They can either accept the request -- in which
case the request object is destroyed after the selected
HttpdHandler processes the request; or they
can reject the request, in which case, the next handler in the
chain is called. If no more handlers are present, some default
error processing is performed.



Each HttpdHandler is associated with a
prefix string. This string represents the first
N characters that a URI must
begin with for that handler to be considered
responsible for that request. The
Httpd class maintains a linked list sorted
by order of prefix length.



## Handler Mapping Precedence


|  |  |
| --- | --- |
| /web/dynamic/ | Handler 1 |
| /cgi-bin/ | Handler 2 |
| /web/ | Handler 3 |
| / | Handler 4 |


Requests will always try the most specific URL
prefix first. So a request for /web/dynamic/foo.html would be passed to
handler 1 in this example, whereas a request for /web/foo.html would be passed to handler
3.