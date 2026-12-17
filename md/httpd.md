# <classname>Httpd</classname> Reference

## Introduction



Httpd is the highest level object in
Seminole's hierarchy. It serves as a container for every other
object in the system, and provides the following services:

* Startup and shutdown of Seminole
* Security checks prior to request handler invocation
* Acceptance and management of incoming connections, including the
  creation and maintenance of sub-processes, jobs, or threads
* Interface hooks for internationalization
* Interface hooks for adding and removing new request handlers

## Public Methods

### <function>ServerName</function>



virtual const char
\*Httpd::ServerName



Returns the brand name of the web server.



This is an overrideable method; it can be used for
internationalization and product customization purposes.

### <function>Start</function>



bool
Httpd::Start



Perform the appropriate network layer initialization and begin
accepting HTTP requests. Returns
true when startup is successful,
false otherwise.

### <function>Stop</function>



void
Httpd::Stop



Perform a graceful shutdown and cease accepting
HTTP requests.

### <function>ServerHost</function>



const char \*
Httpd::ServerHost



Returns the machine hostname associated with this instance of
Httpd. This value is simply the second
argument of the class constructor.

### <function>Remove</function>



HttpdHandler
\*Httpd::Remove
HttpdHandler \*p\_handler



HttpdHandler
\*Httpd::Remove
const char \*p\_prefix



Remove the specified handler/prefix mapping; a prefix can be
supplied, in which case the corresponding handler will be removed,
or a direct pointer to the unwanted handler can be supplied, in
which case that handler is removed.



Returns a pointer to the handler which was removed, or
`NULL` if no matching handler was found.

### <function>Port</function>



HttpdIpPort
Httpd::Port



Returns the network port to which this instance of
Httpd is bound (specified as the first
argument of the class constructor).

## Public Data

### <varname>mpHandlers</varname>



`HttpdHandler
\*`mpHandlers;



A singly linked list of HttpdHandlers,
sorted in decreasing path prefix length order. The final
HttpdHandler in the list will return
`NULL` when its Next method is
called.