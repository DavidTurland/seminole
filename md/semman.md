# Seminole Developer's Guide

* M.Grosberg
* A.Hoerter

2001Mark Grosberg



This book would have been possible without Lucky, but she was still a
good cat.



# Introduction



Seminole is a small, multi-threaded web server designed for use in
embedded systems, and distributed under an extremely liberal
licensing policy. It is written in C++ with an eye towards
portability as well as modularity. The services of the underlying
operating system are abstracted with a few simple functions and
`typedef`s.



Seminole is designed with two main objectives in mind (according to
the original author):

* Smallest possible executable size (binary code must be smaller than
  24K on a typical MCU).
* Good performance on slow processors.

This manual is intended for anyone who will be including Seminole in
another system, using it as a standalone HTTP
server, or extending Seminole in some way. The first chapter
provides a general overview of Seminole's architecture and runtime
flow. A comprehensive class reference follows, with one class per
chapter, documenting each public method and any other relevant data
structures. Finally, one chapter each is devoted to porting
Seminole to new platforms and writing extensions to Seminole.



Comments and corrections concerning this documentation are welcome,
and may be sent via Internet mail to
shttpd-general@conman.org.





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







# <classname>HttpdUtilities</classname> Reference

## Introduction



HttpdUtilities is a static class that is used
to hold various helper routines that the Seminole core depends on.



Most of these routines may be called by your handlers as well,
so it is important that they be well understood.

## Public Methods

### <function>StrVCat</function>



char
\*HttpdUtilities::StrVCat
const char \*p\_first
...



This routine will concatenate a `NULL` terminated list of
strings and return a pointer to the resultant string in
storage obtained from malloc().



It is important to terminate the list with
(char \*)0, not
`NULL`, because some CPU
architectures have different `NULL` pointer
representations for different types and the compiler does not know
the type of the pointer because it is a variable argument list.

### <function>StrChop</function>



char
\*HttpdUtilities::StrChop
char \*&p\_string



This routine will tokenize a white-space delimited string. A
pointer to the next token (within p\_string) is returned by the function.
In addition, p\_string is
updated to point to the next token so that successive calls to
StrChop will tokenize an entire input string.
An empty string is returned when no more tokens are available.

### <function>StrCmpi</function>



int
HttpdUtilities::StrCmpi
const char \*p\_a
const char \*p\_b



Carry out a case-insensitive lexicographic comparison between
p\_a and p\_b. Returns
0 if they are equal, less than 0 if
p\_a is lexicographically
less than p\_b, or greater
than 0 if p\_a is
lexicographically greater than p\_b.

### <function>GetLcExtension</function>



char
\*HttpdUtilities::GetLcExtension
char \*p\_file\_name



Get the extension of a file name (in lower case).



The input string is modified in place and the return value points
into that string. You should make a copy of the string for this
routine if you need it after the extension is obtained.

### <function>GetComponentPath</function>



char
\*HttpdUtilities::GetComponentPath
const char \*p\_uri
const char
\*p\_filename



Concatenate the two passed strings to form a single
path. Trailing forward slashes are adjusted so as to avoid
duplicates.

### <function>Normalize</function>



char
\*HttpdUtilities::Normalize
const char \*uri
const char
\*prefix



Prepends the string prefix
to the string uri and
removes any . or .. references. It
returns a pointer to the resultant string in storage obtained from
malloc(). It is the caller's responsibility
to free it (using ).

### <function>HasTrailingSlash</function>



bool
HttpdUtilities::HasTrailingSlash
const char \*p\_path



This function returns true if
p\_path ends in a forward
slash.

### <function>HasPrefix</function>



bool
HttpdUtilities::HasPrefix
const char \*p\_str
const char \*p\_prefix



Determine if a string has a certain prefix (case insensitive).

### <function>IsUriProtocol</function>



bool
HttpdUtilities::IsUriProtocol
const char \*p\_uri



Determine if a URI contains a protocol. The
currently supported protocols are:

* http:
* ftp:
* file:

This is useful for deciding if a URL is
relative or absolute.

### <function>UriEncode</function>



char \*HttpdUtilities::UriEncode
const char \*p\_uri



URL-encode a string, being safe about what we
quote. Returns a pointer to an encoded string on success,
`NULL` on failure. It is the caller's
responsibility to free it (using ).

### <function>UriDecode</function>



char \*HttpdUtilities::UriDecode
const char \*p\_encoded



URL-decode a string, being safe about what we
quote. Returns a pointer to the decoded string on success,
`NULL` on failure. It is the caller's
responsibility to free it (using ).

### <function>HtmlQuote</function>



char \*HttpdUtilities::HtmlQuote
const char \*p\_str



Escape any HTML specific character entities in
p\_str. Returns a pointer to
an encoded string on success, `NULL` on failure.
It is the caller's responsibility to free it (using ).

### <function>Lookup</function>



const char \*HttpdUtilities::Lookup
const HttpdPair \*p\_table
size\_t table\_size
const char \*p\_key
int (\*p\_comp)(const char \*p\_a, const char \*p\_b)



Carries out a binary search for key p\_key in the pre-sorted table
p\_table, which contains
table\_size elements. If
desired, the user-supplied comparison function p\_comp is used, otherwise
strcmp() is called.



Returns the discovered value upon success, `NULL`
upon failure.

### <function>FormatTime</function>



void HttpdUtilities::FormatTime
char \*p\_buf
size\_t bufsz
const char \*p\_format
time\_t t



Formats ANSI C time\_t value
t according to the specification
supplied in p\_format, and
stores the result in p\_buf
(previously allocated by the caller to be bufsz in length.)



For more information, please refer to your C library documentation
on the standard strftime() function.

## Public Data

### <varname>mRoot</varname>



`const char`
mRoot[];



This variable represents the path separator used in concatenating
path segments, and other miscellaneous uses. Its default value of
/ should not be changed without considerable
thought, since URI formatting standards specify
it as a hierarchical separator.

### <varname>mNetTimeFormat</varname>



`const char` mNetTimeFormat[]
;



Supplied as a parameter to ,
this is a string representing the desired human-readable format to
which system time should be converted. In an
ANSI C environment, the underlying library
function ultimately responsible for this transformation is
strftime(). For further information on the
contents of this variable, local C library documentation on that
function should be consulted.







# <classname>HttpdWritable</classname> Reference

## Introduction



The HttpdWritable is a base class that represents
a sink of data. Typically this is the base class for a socket but can
also be derived into other base classes.

## Public Methods

### <function>Write</function>



int
HttpdWritable::Write
size\_t sz
const void \*p\_data



This pure virtual function is the interface for writing data to
the sink. On success, sz bytes are written
to the sink from the buffer pointed to by p\_data.



Upon success, `0` is returned; otherwise a system
dependent error value is returned (see ).

### <function>Printf</function>



int
HttpdWritable::Printf
const char \*p\_format
...



This method implements a subset of the features provided by
ANSI C's printf() library
function. Formatted output is written to the writable using the
abstract HttpdWritable::Write
method. Permissible format specifiers are as follows:

**Supported Print Format Specifications**

| Specification | Argument Type |
| --- | --- |
| `%s` | String (char pointer) |
| `%t` | unsigned long |
| `%%` | Literal percent sign (`%`) |
| `%d` | int |
| `%f` | Filler |

Upon success, `0` is returned; otherwise a system
dependent error value is returned (see ).







# <classname>HttpdDataSource</classname> Reference

## Introduction



The HttpdDataSource is a base class that represents
a source of data. Examples are things like flash chips, files, and memory
buffers.

## Public Methods

### <function>ReadAt</function> (Generic)



int
HttpdDataSource::ReadAt
void \*p\_data
size\_t sz
unsigned long offset



This pure virtual function is the interface for reading data from
the source. On success, sz bytes are written
to the buffer pointed to by p\_data starting at
offset bytes from the start of the data from the
source.



Upon success, `0` is returned; otherwise a system
dependent error value is returned (see ).

### <function>ReadAt</function> (unsigned long)



int
HttpdDataSource::ReadAt
unsigned long &val
unsigned long offset



This method reads an unsigned long value (at least 32-bits in length)
from the source starting at offset offset from
the start of the data in the source.



Upon success, `0` is returned; otherwise a system
dependent error value is returned (see ).

### <function>ReadAt</function> (unsigned short)



int
HttpdDataSource::ReadAt
unsigned short &val
unsigned long offset



This method reads an unsigned short value (at least 16-bits in length)
from the source starting at offset offset from
the start of the data in the source.



Upon success, `0` is returned; otherwise a system
dependent error value is returned (see ).

### <function>AddressOf</function>



const void \*
HttpdDataSource::AddressOf
unsigned long offset
size\_t sz



Some sources of data are accessible directly via a memory address.
For those kinds of sources this method allows access to the memory
space. If a HttpdDataSource does not support
access via a pointer this function can safely return
`NULL` and the data will be accessed using the
ReadAt methods.



If the data can be mapped for sz bytes
starting at offset from the start of the data in
the source, the mapped address should be returned. The returned address
should be valid until ReleaseAddress is called on
the returned pointer.



This function should only be implemented for cases where access through
a pointer would be faster than calls to ReadAt.
For example, allocating a buffer and reading the contents of a file into
it is not really any more efficient than having the data read into a
buffer provided to ReadAt.



However, something like a Disk-On-Chip with a memory-mapping window
would be appropriate.

### <function>ReleaseAddress</function>



void
HttpdDataSource::ReleaseAddress
const void \*p\_addr



This method releases any resources associated with a mapped address
obtained from AddressOf.







# <classname>HttpdMemoryDataSource</classname> Reference

## Introduction



The HttpdMemoryDataSource is a class that
abstracts an addressable region of memory as a data source
(see ).




Only the methods in addition to those that are part of the abstract
interface are documented here.

## Public Methods

### <function>HttpdMemoryDataSource</function>



HttpdMemoryDataSource::HttpdMemoryDataSource
void \*p\_data
size\_t sz



This function initializes a memory data source that points to
p\_data and is sz bytes
in length.







# <classname>HttpdRequest</classname> Reference

## Introduction



HttpdRequest represents a single
HTTP request in time being handled by Seminole.
An HttpdRequest object is instantiated by the
Server() method within
Httpd for each incoming request, and then
discarded once a handler either processes the request or no handler
is found to do so.



The constructor of this class performs some basic request
processing before a handler is located:

* The request is parsed and checked for syntactic validity
* Public variables are populated with various things of interest in
  the headers
* MIME headers are tokenized, and the entire
  header list sorted

Understanding the contents and interfaces of
HttpdRequest is quite important when writing
a new handler class, since it is the primary unit of data passed
from Seminole's core to the handlers.



Once a request is received by a handler and the necessary
processing performed, the next step is naturally to send a
response. HttpdRequest provides methods to
do this also; for most handlers the starting point will often be
ResponseHeader().

## Public Methods

### <function>Server</function>



Httpd
\*HttpdRequest::Server



Returns a pointer to the Httpd object which
instantiated this HttpdRequest.

### <function>Method</function>



const char
\*HttpdRequest::Method



Returns a character pointer to a string describing the
HTTP method associated with this
HttpdRequest (`GET`,
`PUT`, and so on).

### <function>Protocol</function>



HttpdProtocolVersion
HttpdRequest::Protocol



Returns an HttpdProtocolVersion value specifying the
HTTP version associated with this
HttpdRequest.

### <function>Path</function>



char
\*HttpdRequest::Path



Returns a character pointer to the path component of the
URI contained within this
HttpdRequest, exactly as it was sent by the
client.

### <function>ClientAddr</function>



const HttpdIpAddress
HttpdRequest::ClientAddr



Returns the client IP address for this request.

### <function>Socket</function>



HttpdSocket
&HttpdRequest::Socket



Returns the HttpdSocket object which provides
communication with this request's client.

### <function>Header</function>



const char
\*HttpdRequest::Header
const char \*p\_mime



Returns the value associated with HTTP request
header p\_mime, or
`NULL` if the header is not found.

### <function>ParseHttpVersion</function>



HttpdProtocolVersion
HttpdRequest::ParseHttpVersion
const char \*p\_version



Given an HTTP version string p\_version, return a representative
HttpdProtocolVersion value. If no version can be
distinguished, the constant referring to HTTP
version 0.9 is returned (that protocol version is recognized by
its lack of version identification on the wire).



The expected formatting of p\_version is
`HTTP/`X`.`Y,
where X represents the major version,
and Y the minor version.



A list of current protocol version constants can be found in , to simplify comparisons.

### <function>CompleteUri</function>



const char \*
HttpdRequest::CompleteUri



If a full request URI was presented as the argument
to the request then this method will return that URI.
If the request did not include a full URI, then this
method returns `NULL`.

### <function>LastReq</function>



bool
HttpdRequest::LastReq



This method determines if this is the last request that will be
processed by the current connection. This can be the case if any of
the previous request processing resulted in a case that requests
the end of the connection.



This is most typically done because a content handler was not able to
determine the content-length of the data it was going to send. There
are also administrative reasons for why this request may be the last,
such as a timeout waiting for a request or limit or quota reached.

### <function>SetLastReq</function>



void
HttpdRequest::SetLastReq



This forces this request to be the last on the connection. After
calling this method, LastReq will return
true. There is no way to undo the
effects of this method once called.



This method must be called before Respond,
ResponseHeader, Redirect
is called. This restriction is because part of the HTTP
protocol specification requires that a `Connection: close`
header be sent out on the last result.

### <function>RequestedHostName</function>



const char \*
HttpdRequest::RequestedHostName



This method returns the name of the host that was requested. There are
several different ways this is obtained depending on the structure
of the request. On failure, `NULL` is returned.

### <function>NeedHeaders</function>



bool
HttpdRequest::NeedHeaders



Indicates whether the current request requires
HTTP headers to be printed within the response.



Returns true if headers are needed,
false if not.

### <function>ResponseHeader</function>



void
HttpdRequest::ResponseHeader
int resp
const char \*&p\_xlat



Send a basic set of HTTP response headers to
the client, possibly in preparation for further data from a
handler. The status code to be sent is provided in resp. It is subsequently translated
into a human-readable string, a pointer to which is copied into
p\_xlat.



The currently supported response codes are detailed in . For a more detailed discussion of the
circumstances under which a given code might be used, the reader
is referred to the appropriate standards document, RFC
2616 (Hypertext Transfer Protocol 1.1) or previous
versions as appropriate to the desired application.

**Supported <acronym>HTTP</acronym> Response Codes**

| Constant | HTTP Code | Meaning |
| --- | --- | --- |
| HTTPD\_RESP\_CONTINUE | `100` | Continue with request |
| HTTPD\_RESP\_PROTOCOL | `101` | Protocol switch OK |
| HTTPD\_RESP\_OK | `200` | Request succeeded |
| HTTPD\_RESP\_CREATED | `201` | Request for resource creation succeeded |
| HTTPD\_RESP\_ACCEPTED | `202` | Request accepted |
| HTTPD\_RESP\_NONAUTH\_INFO | `203` | Metainformation not authoritative |
| HTTPD\_RESP\_NO\_CONTENT | `204` | Request succeeded, no entity-body |
| HTTPD\_RESP\_SOME\_CONTENT | `205` | Request succeeded, client to reset view |
| HTTPD\_RESP\_MULTI\_CHOICE | `300` | Requested resource has multiple representations |
| HTTPD\_RESP\_MOVED\_PERM | `301` | Requested resource has new, permanent URI |
| HTTPD\_RESP\_MOVED\_TEMP | `302` | Requested resource has new, temporary URI |
| HTTPD\_RESP\_SEE\_OTHER | `303` | Requested resource has moved, use `GET` to new URI |
| HTTPD\_RESP\_NOT\_MODIFIED | `304` | Conditional `GET`, but document not modified |
| HTTPD\_RESP\_USE\_PROXY | `305` | Requested resource must be accessed via a proxy |
| HTTPD\_RESP\_NEO\_TEMP\_MOVED | `307` | Requested resource has new, temporary URI |
| HTTPD\_RESP\_BAD\_REQ | `400` | Malformed request syntax |
| HTTPD\_RESP\_UNAUTHORIZED | `401` | Request requires authentication, but none was provided or incorrect credentials were supplied |
| HTTPD\_RESP\_PAYMENT\_REQ | `402` | Reserved for future use |
| HTTPD\_RESP\_FORBIDDEN | `403` | Request administratively forbidden |
| HTTPD\_RESP\_NOT\_FOUND | `404` | Requested URI was not found |
| HTTPD\_RESP\_METHOD\_NOT\_ALLOWED | `405` | Request method specified not legal for this URI |
| HTTPD\_RESP\_NOT\_ACCEPTABLE | `406` | Resource requested cannot generate response entities acceptable to the client |
| HTTPD\_RESP\_PROXY\_AUTH | `407` | Authentication required to use a proxy, but none was provided or incorrect credentials were supplied |
| HTTPD\_RESP\_REQUEST\_TIMEOUT | `408` | Client request timeout |
| HTTPD\_RESP\_CONFLICT | `409` | Current resource state in conflict with request |
| HTTPD\_RESP\_GONE | `410` | Requested resource not available, and no new URI is known |
| HTTPD\_RESP\_LENGTH\_REQ | `411` | Missing `Content-Length:` header |
| HTTPD\_RESP\_PRECOND\_FAILED | `412` | Request pre-condition failed on server side |
| HTTPD\_RESP\_TOO\_LARGE | `413` | Request entity too large |
| HTTPD\_RESP\_URI\_TOO\_LARGE | `414` | Request URI too long |
| HTTPD\_RESP\_UNSUPPORTED\_MEDIA | `415` | Unsupported media type for requested resource and method |
| HTTPD\_RESP\_RANGE | `416` | Resource extent does not match requested range |
| HTTPD\_RESP\_EXPECTATION\_FAILED | `417` | Client expectation cannot be met by server |
| HTTPD\_RESP\_SRV\_ERROR | `500` | Unexpected server error |
| HTTPD\_RESP\_METHOD\_NOT\_IMPL | `501` | Unrecognized or unimplemented request method |
| HTTPD\_RESP\_BAD\_GATEWAY | `502` | Invalid response from upstream provider |
| HTTPD\_RESP\_UNAVAILABLE | `503` | Temporary inability to service request |
| HTTPD\_RESP\_GATEWAY\_TIMEOUT | `504` | Timeout on upstream provider response |
| HTTPD\_RESP\_HTTP\_VERSION | `505` | Requested HTTP version not supported |

### <function>ResponseBody</function>



void
HttpdRequest::ResponseBody
int status
const char \*p\_title



This method is used to send a simple
HTML-formatted document in accompaniment to
HTTP error responses. An
HTTP status code is provided in status; see for possible values. p\_title points to the text to be used
within the HTML <TITLE> element.

### <function>Respond</function>



void HttpdRequest::Respond
int status



This method generally encapsulates the and
methods, and is used as a general error
handling mechanism when HTTP errors and
associated human-readable messages are to be sent to a client. An
HTTP status code is provided in status. See for possible values.

### <function>Redirect</function>



void HttpdRequest::Redirect
int status
const char \*p\_location



Causes an HTTP redirect to be sent to the
client. p\_location should
point to a string containing the path or URI
the client should be redirected to. The redirect is sent with the
HTTP status code status; see for possible values.




p\_location should always be
normalized (using ).



The HttpdRedirector class provides a
general handler for redirecting portions of Seminole's
URL space, and would normally encapsulate
Redirect(). It is suggested that
HttpdRedirector be used when possible or
sensible.

## Public Data



HttpdRequest contains no publically
accessible data members. Methods are provided to access relevant
information when necessary.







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







# <classname>HttpdSocket</classname> Reference

## Introduction



HttpdSocket serves as a container for
platform-specific network operations, and provides abstract access
to a communication endpoint connected with a client.



HttpdSocket is derived from
HttpdWritable and provides an implementation for
its abstract interface.



The current implementation of HttpdSocket
closely mirrors the Berkeley sockets API, and
hence will be quite familiar to experienced UNIX or WinSock programmers. It is
expected that additional abstraction or separation of platform
independent and dependent code will occur in this area, so its
interfaces are subject to future change.



The HttpdSocket is derived from
and thus provides an interface for
writing data.



Generally, HttpdSocket itself is
encapsulated by an HttpdRequest object, so
it is often of little concern to programmers modifying Seminole
within the existing framework (e.g. adding a handler).

## Public Methods

### <function>Write</function>



int
HttpdSocket::Write
size\_t nbytes
const void \*ptr



Given a pointer ptr to a
block of storage nbytes bytes in
length, attempt to write the data therein to a network endpoint
(socket).



It is important to note that some network APIs
have semantics which make it possible for writes to return
successfully, yet incomplete, as opposed to blocking until an
error occurs or all data has been written.
Write takes the latter approach, so Seminole
programmers need not make allowances for it.



Upon success, `0` is returned; otherwise a system
dependent error value is returned (see ).

### <function>ReadN</function>



ssize\_t
HttpdSocket::ReadN
void \*ptr
size\_t nbytes



Given a pointer ptr to a
block of previously allocated storage, read
nbytes bytes of data from a
network endpoint (socket).



It is important to note that some network APIs
have semantics which make it possible for reads to return
successfully, yet incomplete, as opposed to blocking until an
error occurs or all data has been read.
WriteN takes the latter approach, so Seminole
programmers need not make allowances for it.



Returns the total number of bytes read upon success, or a
platform-dependent negative value upon error.

### <function>Gets</function>



bool
HttpdSocket::Gets
char \*p\_buf
size\_t maxbuf
unsigned int timeout



Given a pointer p\_buf to a
block of previously allocated storage, read one line from the
communications endpoint represented by the parent
HttpdSocket object, assuming that each line
is terminated by a newline character (ASCII
line feed). The value of maxbuf
is used to advise Gets() of the maximum length
of the storage pointed to by p\_buf. The resulting string is
terminated by an ASCII `NUL`
character.



It is worth noting that a carriage return may be embedded in the
buffer, as Gets() does not purge them.



If an entire input line is not received in
timeout seconds this function
should return false.



Returns true on success,
false upon failure.

### <function>Socket</function>



bool
HttpdSocket::Socket



Initializes a communications endpoint, which can subsequently be used
to receive a connection from clients, or to establish an outbound
connection with a server.



Calling Socket() is a generally a
prerequisite for calling any other method in
HttpdSocket meaningfully.



Returns true on success,
false upon failure.

### <function>Close</function>



void
HttpdSocket::Close



Destroys the communications endpoint associated with the parent
HttpdSocket object.
Close() does not perform an orderly cleanup
of an active connection, so if graceful
termination of a connection is desired, use the
Shutdown() method instead.

### <function>Listen</function>



bool
HttpdSocket::Listen
unsigned short port



Causes a previously initialized communications endpoint to be
placed into a listening state, so that network clients can connect
to it. The local port designated by port is used to discriminate incoming
connections.



Returns true on success,
false upon failure.

### <function>Connect</function>



bool
HttpdSocket::Connect
HttpdIpAddress addr
unsigned short port



Causes a previously initialized communications endpoint to be
connected with a remote system and process. The remote system's
network address is provided in addr, while the remote port is provided
in port.



Returns true on success,
false upon failure.

### <function>Shutdown</function>



void
HttpdSocket::Shutdown



Destroys the communications endpoint associated with the parent
HttpdSocket object. The currently
established connection, if any, is first closed in an orderly
fashion.

### <function>Accept</function>



bool
HttpdSocket::Accept
HttpdParameter &con
HttpdIpAddress &client\_addr



Accept incoming connections to the communications endpoint
(previously prepared with Listen())
contained within the parent HttpdSocket
object.



Upon successful acceptance of a new connection, the peer's network
address is placed in client\_addr, while a handle for the
connection itself is placed in con. Once the new connection is
appropriately dispatched (typically by the creation of a new
server thread, process, or task), Accept() can be
called again to set up the next incoming connection request on the
original endpoint. Thus, each connection accepted creates a new,
unique pair of endpoints.



Returns true on success,
false upon failure.




If necessary, a newly accepted connection should be aborted by means
of the method.

### <function>Cancel</function>



static void
HttpdSocket::Cancel
HttpdParameter param



After acceptance of a new connection via
, it is possible to find that
the connection should be prematurely ended, either for
administrative reasons or system errors. In that case, the new
connection should be aborted by means of this method.







# <classname>HttpdContentSink</classname> Reference

## Introduction



The HttpdContentSink implements the interface
of . Data written to the
HttpdContentSink is buffered up in memory for later
use.



The most common use is to direct the output of an operation such that the
output data is queued for later transmission. In fact, once stored within
the HttpdContentSink the data can be sent multiple
times.



Another common use of HttpdContentSink is to
buffer up data so that a correct `Content-length`
header can be sent as the result of an HTTP request.




Only the methods in addition to those that are part of the abstract
interface are documented here.

## Public Methods

### <function>ContentLength</function>



size\_t
HttpdContentSink::ContentLength



This function returns the number of bytes queued in the
HttpdContentSink at the current moment.

### <function>SendData</function>



int
HttpdContentSink::SendData
HttpdWritable \*p\_data



This function writes the queued data to the interface specified by
p\_data.



Upon success, `0` is returned; otherwise a system
dependent error value is returned (see ).







# <classname>HttpdRedirector</classname> Reference

## Introduction



HttpdRedirector provides a simple handler
interface for the purpose of sending HTTP
redirect responses to clients. It translates any given request
within its designated URL space to a new
URI, possibly on a different host.

## Public Methods

### <function>HttpdRedirector</function>



HttpdRedirector
const char \*p\_prefix
const char \*p\_newuri
int status



HttpdRedirector's constructor is documented
here, because of its role as the sole interface to the class'
functionality. After object creation, redirectors are installed
into the Seminole handler chain at runtime just as any other
handler.



The URL prefix for which this redirector will
handle requests is provided in p\_prefix. The new
URI to which clients are redirected is provided
in p\_newuri. If a local
pathname is provided (i.e. the redirect is local to this Seminole
host), then it must be normalized, meaning that it should not
contain relative path references (such as
. or
..), and it must end with a forward
slash (/). An appropriate
HTTP status code is given by status (see for possible values).

## Public Data

### <varname>mpNewUri</varname>



`char
\*`mpNewUri;



A pointer to a string representing the URI to
which requests for this HttpdRedirector
object are to be redirected. If the new destination is a pathname
rather than a complete URI, the implied server
is the current one.

### <varname>mStatusCode</varname>



`int`mStatusCode;



Contains the desired HTTP status code to be
used when issuing a redirect to a client (see for possible values).







# <classname>HttpdCgiParameter</classname> Reference

## Introduction



Serving anything more complex than static documents via
HTTP typically requires use of the Common
Gateway Interface, or CGI.
CGI parameters are passed by encoding them in
URI strings, or through use of the
`POST` method. Seminole provides common
mechanisms to decode and parse CGI parameters
within the HttpdCgiParameter class.

## Public Methods

### <function>ParseUriString</function>



HttpdCgiParameter \*HttpdCgiParameter::ParseUriString
char \*p\_uri



Given a set of URL-encoded
CGI parameters in p\_uri, returns a pointer to a
HttpdCgiParameter object containing the
decoded parameters. Each subsequent parameter can be obtained by
following each HttpdCgiParameter's
mpNext pointer. `NULL` is
returned if there are no encoded parameters in the given
URL or URI.



The caller is expected to free the returned pointer using
, if the call is successful.




Once parsed, the encoded parameters are removed from the string
indicated by p\_uri. If the
caller needs to retain the original string, a local copy should
be made first.

### <function>ParsePostData</function>



HttpdCgiParameter
\*HttpdCgiParameter::ParsePostData
HttpdRequest \*p\_request



Parse data sent via the HTTP
`POST` method, in the request p\_request. A pointer to a
HttpdCgiParameter object containing the
decoded parameters is returned. Each subsequent parameter can be
obtained by following each
HttpdCgiParameter's
mpNext pointer. `NULL` if none
are found or there is an error in processing.



The caller is expected to free the returned pointer using
, if the call is successful.

### <function>FreeList</function>



void
HttpdCgiParameter::FreeList
HttpdCgiParameter \*p\_list



Destroys a HttpdCgiParameter object, and
frees its resources. CGI handlers should call
this method when finished with their processing.

## Public Data

### <varname>mPair</varname>



`HttpdPair` mPair;



The parameter name and value of this
HttpdCgiParameter.

### <varname>mpNext</varname>



`HttpdCgiParameter
\*`mpNext;



A pointer to the next HttpdCgiParameter
object on the list, or `NULL` if this object is the
last member of the list.







# <classname>HttpdResponseMsg</classname> Reference

## Introduction



Since the HTTP standard has evolved over a long
period of time, the possible responses and actions in a given
transaction can depend on the protocol version and client
capabilities. However, none of this needs to matter for the
purpose of writing new handlers or version-independent extensions.
HttpdResponseMsg, along with
HttpdRequest, serves to encapsulate and hide
the details of translating general protocol actions (such as
generating a redirect) into specific network transmissions. In
fact, HttpdRequest itself encapsulates
HttpdResponseMsg, so there is usually little
need to access this class directly. But its interface is public
should the need arise.

## Public Methods

### <function>Find</function>



const HttpdResponseMsg
&HttpdResponseMsg::Find
int resp



Given HTTP status code resp, return a reference to an
appropriate HttpdResponseMsg object. If
the given status code is unknown or invalid (i.e. it is not listed
in ), then a generic server
error response object will be returned instead.

### <function>Find</function>



const HttpdResponseMsg
&HttpdResponseMsg::Find
int resp
HttpdProtocolVersion vers



Given HTTP status code resp and client protocol version
vers, return a reference to an
appropriate HttpdResponseMsg object. If
the precise status code given is not supported at protocol version
vers, a more general
response in the same status category may be selected instead. If
the given status code is unknown or invalid (i.e. it is not listed
in ), then a generic server
error response object will be returned instead.

## Public Data

### <varname>mStatus</varname>



`const int` mStatus



The HTTP status code associated with this
response (see for possible values).

### <varname>mpName</varname>



`const char \*`mpName



A human-readable translation of the associated response's
mStatus value; for example,
`200` means OK.

### <varname>mpDescription</varname>



`const char \*`mpDescription



A more descriptive human-readable explanation of this response;
for example, a redirection might result in The document has
moved.\n.

### <varname>mVersion</varname>



`HttpdProtocolVersion`mVersion



The minimum HTTP protocol version required to
understand this response.







# <classname>HttpdTimeStamp</classname> Reference

## Introduction



The profusion of alternative time and date format conventions makes
it advantageous to provide a single point of conversion and
storage. HttpdTimeStamp provides such an
interface. Methods are provided to populate its member variables
from ANSI C time\_t values and
various character string formats, as well as to compare a
previously constructed HttpdTimeStamp with a
current one.

## Public Methods

### <function>Parse</function>



bool
HttpdTimeStamp::Parse
const char \*p\_str\_rep



Given formatted string p\_str\_rep, populate the parent object's
member variables with time and date information. The input
character string may be formatted in a few alternative ways, as
described by the following table:

**Supported Time Format Specifications**

| Format Type | Example |
| --- | --- |
| RFC 822 | Sun, 06 Nov 1994 08:49:37 GMT |
| RFC 850 | Sunday, 06-Nov-94 08:49:37 GMT |
| ANSI C asctime() | Sun Nov 6 08:49:37 1994 |

Returns true upon success,
false upon failure.

### <function>Convert</function>



bool
HttpdTimeStamp::Convert
const struct tm \*p\_tm



Given a pointer to an ANSI C time structure
p\_tm, populate the member
variables of the current HttpdTimeStamp object.



Returns true upon success,
false upon failure.

### <function>Compare</function>



int
HttpdTimeStamp::Compare
const HttpdTimeStamp \*p\_to



Compares the parent HttpdTimeStamp object
with the one indicated by p\_to, and indicates their relationship
along a timeline.



Returns -1 if p\_to is in the future relative to the
called HttpdTimeStamp,
0 if they are equal, or
1 if p\_to is in the past.

## Public Data

### <varname>mDay</varname>



`unsigned int` mDay



The numerical day-of-month (e.g. `16`).

### <varname>mMonth</varname>



`unsigned int` mMonth



An internal table index resulting in an English representation of
the month.

### <varname>mYear</varname>



`unsigned int` mYear



The numerical year (e.g. `1996`).

### <varname>mHour</varname>



`unsigned int` mHour



The numerical hour (e.g. `07`).

### <varname>mMinute</varname>



`unsigned int` mMinute



The numerical minute (e.g. `54`).

### <varname>mSecond</varname>



`unsigned int` mSecond



The numerical second (e.g. `33`).







# <classname>HttpdOpSys</classname> Reference

## Introduction



HttpdOpSys serves as an abstraction layer
between Seminole's platform-independent code and the specific
interfaces offered by the host operating system. Primarily, it
provides generic memory and process management facilities, since
these are the most basic requirements for Seminole.



More detailed architectural discussion of Seminole's portability
mechanisms can be found in .



When requesting services from the underlying host operating system
through HttpdOpSys, it is possible for
internal errors to eventually be returned to the caller within
Seminole. However, these errors are abstracted to generic
equivalents which are descriptive of the error condition, but do
not depend on any platform-specific representation. The possible
OS errors are listed in .

**OS Abstraction Layer Error Codes**

| Constant | Meaning |
| --- | --- |
| ERR\_NOTFOUND | File, directory, or entity not found |
| ERR\_SYSPERM | Administrative permission denied |
| ERR\_NOTREADY | Device, resource, or unit not ready |
| ERR\_LIMITRCHD | Maximum limit or capacity reached |
| ERR\_IO | Low-level or hardware I/O error |
| ERR\_WRONGTYPE | Inappropriate type or target for operation |
| ERR\_OUTOFMEM | Ran out of memory |
| ERR\_BADPARAM | Invalid or out-of-range parameter |
| ERR\_BADFORMAT | The provided data is corrupted or not in a valid format. |
| ERR\_UNKNOWN | Unknown/untranslatable error |

## Public Methods

### <function>Malloc</function>



void
\*HttpdOpSys::Malloc
size\_t sz



Allocate new memory sz bytes
in length.



Returns a pointer to a buffer of at least the requested size,
taking into account host alignment requirements, or
`NULL` upon error.

### <function>Free</function>



void
HttpdOpSys::Free
void \*p\_ptr



Release a block of allocated memory pointed to by p\_ptr.

### <function>Realloc</function>



void
\*HttpdOpSys::Realloc
void \*p\_oldptr
size\_t newsz



Expand or shrink the size of the memory block pointed to by p\_oldptr, to be newsz bytes in length.



Returns a revised pointer upon success, or `NULL`
upon failure.




If Realloc() fails to change the size of a
given block of memory, the original block is invalidated and
cannot be used.

### <function>Fork</function>



bool
HttpdOpSys::Fork
void (\*p\_func)(HttpdParameter p1, HttpdParameter p2,
HttpdParameter p3)
HttpdParameter p1
HttpdParameter p2
HttpdParameter p3



Create a new process, job, or task (depending on the host
platform), which will immediately enter the function p\_func, passing it p1, p2, and p3 as arguments.



Returns true upon successful process
creation, false upon failure.

### <function>JoinAll</function>



void
HttpdOpSys::JoinAll



This method is called after Httpd ceases to
Fork() new threads, in order to wait for
existing threads to die. This is done to ensure internal
consistency of the handler chain.



When JoinAll() returns, all subthreads have
completed their processing and exited.

### <function>NativeFileSystem</function>



HttpdFileSystem \*
HttpdOpSys::NativeFileSystem



Some operating systems have their own native file systems (well, most
actually). On these systems, the native filesystem is abstracted
as a interface
(HttpdFileSystem).



On operating systems that do not have a native file system available
this routine shall return `NULL`.

### <function>OpenSystemFile</function>



int
HttpdOpSys::OpenSystemFile
const char \*p\_filename
HttpdDataSource \*&p\_source



This routine maps a native operating system file to a
abstraction.



The address of the created data source object is placed in
p\_source. When the object is no longer
needed it should be released with .



Upon success, `0` is returned; otherwise a system
dependent error value is returned (see ).




This routine is optional and does not have to be implemented.
If implemented, the symbol HTTPD\_HAVE\_NATIVE\_FILE\_SOURCES
should be defined.

### <function>CloseSystemFile</function>



void
HttpdOpSys::CloseSystemFile
HttpdDataSource \*p\_source



This releases the file mapping created with
. The data source pointed to by
p\_source is no longer valid after this
method is called.

## Public Data



HttpdOpSys contains no publically
accessible data members.







# <classname>HttpdFileSystem</classname> Reference

## Introduction



An HttpdFileSystem is an abstraction of a particular
namespace of files. This class is derived and implemented by
various file system providers.



Filesystem/backing store concepts can range
from a fully hierarchical tree with long filenames to a flat
namespace with very contrained naming conventions, or possibly a
single binary image containing discrete chunks of data. Seminole
abstracts filesystem services using an abstract interface
built around the HttpdOpSys,
HttpdFileInfo,
HttpdFile, and
HttpdDirectory objects.
The abstraction is designed to be as generic as possible.
For example, some filesystems have two distinct concepts when
opening up a file:

* Locating the file and computing an internal
  identifier from the name.
* Actually transporting the file data from the storage medium to
  the requesting code.

Seminole separates the concept of the file metadata from the data. This
makes opening a file a two-step process:

- Build a HttpdFileInfo object that is
  attached to the file.
- Open the file based on the HttpdFileInfo
  object and the requested access.


In the case of filesystems where these two concepts are a single
atomic operation, the abstraction layer can simply keep a file name
as part of the HttpdFileInfo object.



There can be any number of file systems present at the same time, all
abstracted by HttpdFileSystem instances.
Instances of this interface serve as factories for
, , and
objects from a file system.

## Public Methods

### <function>FileInfo</function>



int
HttpdFileSystem::FileInfo
const char \*p\_path
HttpdFileInfo &info



This method obtains information about a file named
p\_path and places it into
info. The info
object can then be used to open the file (or directory) for
access.



In addition, the data within the info object
can be queried without the overhead of opening the file.

### <function>Open</function> (file)



int
HttpdFileSystem::Open
const HttpdFileInfo &info
int mode
HttpdFile \*&p\_file



Assuming that IsDir is not true for
info, the associated file is opened. The address
of the opened file system object is placed in
p\_file. For mode, it can
be one of
`HttpdFileSystem::FILE\_READ\_ONLY`
or
`HttpdFileSystem::FILE\_READ\_WRITE`
depending on the desired access.



An error code from is returned.

### <function>Open</function> (directory)



int
HttpdFileSystem::Open
const HttpdFileInfo &info
HttpdDirectory \*&p\_dir



Assuming that IsDir is true for
info, the associated directory is opened
for iteration. The address
of the opened directory object is placed in
p\_file.

An error code from is returned.

## Protected Methods

### <function>CommonFileInfo</function>



int
HttpdFileSystem::CommonFileInfo
const HttpdFileInfo &info



This is a helper routine for subclasses of
HttpdFileSystem. It sets up fields in the
HttpdFileInfo object info
with values for parameters common to all file systems.

## Public Data



This is an abstract interface class and therefore contains no
data members of interest.







# <classname>HttpdRomFileSystem</classname> Reference

## Introduction



HttpdRomFileSystem provides an interface for
the abstract class HttpdFileSystem
which provides an abstract interface for a
.
The structure of the filesystem is stored in a packed form generated
by the tool.



The packed content generated by must be
stored in some form of read-only storage and provided to the
HttpdRomFileSystem via a
class.



This class can be used independantly of Seminole. However, the file system
semantics implemented by this class are really oriented for
HTTP style transactions. Files are directly associated
with MIME types and there is no concept of a
current working directory. The ROM filesystem is designed
to have full path names for the most efficient file lookup.




Only the methods in addition to those that are part of the abstract
interface are documented here.

## Public Methods

### <function>Mount</function>



int
HttpdRomFileSystem::Mount
HttpdDataSource \*p\_source



This method should be called once after the construction of the
HttpdRomFileSystem. Given a valid ROM
file system image contained in p\_source,
the ROM filesystem becomes active.



No accesses to the filesystem should be made until it is mounted
without error.



Upon success, `0` is returned; otherwise a system
dependent error value is returned (see ).







# <classname>HttpdFile</classname> Reference

## Introduction



An HttpdFile object represents a valid file
handle suitable for performing
I/O operations on. Its semantics are as
consistent as possible across heterogenous platforms, and this
class should be used to perform file-related tasks in a portable
manner.

## Public Methods

### <function>Read</function>



int
HttpdFile::Read
void \*p\_buffer
size\_t &sz



Read sz bytes
from the parent HttpdFile object, and store
the result in the storage pointed to by p\_buffer.



Upon success, `0` is returned; otherwise a system
dependent error value is returned (see ). sz is updated to reflect the actual
number of bytes read. If end-of-file is reached, success is
returned and sz is set to
`0`.

### <function>Write</function>



int
HttpdFile::Write
const void \*p\_buffer
size\_t sz



Write sz bytes from the
storage pointed to by p\_buffer to the parent
HttpdFile object.



Upon success, `0` is returned; otherwise a system
dependent error value is returned (see ). If successful, all bytes were written
by Write().

### <function>Seek</function>



int
HttpdFile::Seek
long offset
int whence



Change the current position of the seek pointer associated with
the parent HttpdFile. If whence is set to
FILE\_SEEK\_START, offset represents the new absolute
position of the seek pointer. A value of
FILE\_SEEK\_CUR adds offset to the seek pointer's current
position. FILE\_SEEK\_END adds offset to the size of the file and sets
the seek pointer to that value.



Upon success, `0` is returned; otherwise a system
dependent error value is returned (see ).

## Public Data



Other than the constants mentioned in the
Seek() entry, HttpdFile
contains no publically available data members.







# <classname>HttpdFileInfo</classname> Reference

## Introduction



Generally, a distinction is made between a file's contents and
metadata concerning the file. HttpdFile
objects provide access to a file's contents, while
HttpdFileInfo objects provide access to file
metadata. HttpdFileInfo instances are
generally created by the caller and populated by .

## Public Methods

### <function>IsDir</function>



bool
HttpdFileInfo::IsDir



Determine whether this HttpdFileInfo object
refers to a directory, on platforms where this concept exists.



Returns true if a directory,
false if not.

### <function>FileSystem</function> (getter)



HttpdFileSystem \*HttpdFileInfo::FileSystem



Returns the file system provider associated with this file.

### <function>MimeType</function> (getter)



const char
\*HttpdFileInfo::MimeType



Determine the MIME type of the file described
by the parent HttpdFileInfo object.



Returns a pointer to a string containing the
MIME type encoding upon success, or
`NULL` upon failure.




This method should not be considered an absolute guarantee of
file type; some platforms do not provide any method for
explicitly describing a file's contents other than direct
inspection, so on such systems this method provides at best an
educated guess based on naming conventions, etc.

### <function>Size</function> (getter)



unsigned long
HttpdFileInfo::Size



Determine the size in octets of the file described
by the parent HttpdFileInfo object.



Returns the number of octets (on systems with 8-bit bytes, this
also happens to be the number of bytes).

### <function>FileSystem</function> (setter)



void
HttpdFileInfo::FileSystem
HttpdFileSystem \*p\_fs



This method is used to set the associated provider of the file.

### <function>LastModificationTime</function> (setter)



void
HttpdFileInfo::LastModificationTime
const struct tm \*p\_tm



This method is used to set the last modification time of the file
information. Normally it is only used by providers of a
interface.

### <function>CreationTime</function> (setter)



void
HttpdFileInfo::CreationTime
const struct tm \*p\_tm



This method is used to set the creation time of the file
information. Normally it is only used by providers of a
interface.

### <function>Size</function> (setter)



void
HttpdFileInfo::Size
unsigned long sz



This method is used to set the size (in bytes) of the file
information. Normally it is only used by providers of a
interface.

### <function>IsDir</function> (setter)



void
HttpdFileInfo::IsDir
bool is\_it



This method is used to set the directory flag of the file
information. Normally it is only used by providers of a
interface.

### <function>MimeType</function> (setter)



void
HttpdFileInfo::MimeType
const char \*p\_type
bool must\_free



This method is used to set the MIME type of the file
information. If must\_free is true, it is assumed
that the storage for p\_type was allocated
with .
Normally it is only used by providers of a interface.

### <function>Location</function> (getter)



HttpdParameter
HttpdFileInfo::Location



This obtains the location property of the file. This is an internal
value that should be used by a provider
to track the referenced file.



The purpose of the location is to split apart the operation of finding
a file from a catalog and to actually doing I/O from the file. Of course,
for some operating systems (such as POSIX) this can
store the file name if separating these two actions is impossible.



Because this data is specific to a provider only
the associated provider should be used to open the file.

### <function>Location</function> (setter)



void
HttpdFileInfo::Location
HttpdParameter  param
bool must\_free



This method is used to set the location tag of the file
information. If must\_free is true, it is assumed
that the storage for `mpVoid` field of
param was allocated
with .
Normally it is only used by providers of a interface.

## Public Data



HttpdFileInfo contains no publically
accessible data members.







# <classname>HttpdDirectory</classname> Reference

## Introduction



For those filesystems which support the concept of hierarchical
namespaces or file listings,
HttpdDirectory objects provide the ability
to traverse one directory's contents in a linear fashion.

## Public Methods

### <function>Name</function>



const char
\*HttpdDirectory::Name



Return the currently loaded directory entry in this
HttpdDirectory object. The syntax
of the resultant string is entirely system-dependent.



The provided string pointer is valid until the originating
HttpdDirectory is closed.

### <function>Next</function>



bool
HttpdDirectory::Next



Load the next directory entry in series within the parent
HttpdDirectory object.



Returns true if successful,
false if no further directory entries
exist.

### <function>Close</function>



void
HttpdDirectory::Close



Destroy the HttpdDirectory object and release
any allocated resources. After calling this method the pointer to
the HttpdDirectory is no longer valid.

## Public Data



HttpdDirectory contains no publically
accessible data members.







# Seminole Data Types

## Introduction



Seminole defines a small number of custom data types for internal
purposes. Most of these are used in public interfaces, and thus
implementors should be aware of them. This chapter documents such
types.



All definitions are portable (i.e. identical across target
abstraction layer implementations) unless otherwise noted.

## Types

### <type>HttpdUint16</type>



```
typedef unsigned short HttpdUint16;
```



This type is normally defined by the portability layer. It should
be a 16-bit unsigned integer on the target platform. Shown above
is a typical definition for most architectures.

### <type>HttpdUint32</type>



```
typedef unsigned long HttpdUint32;
```



This type is normally defined by the portability layer. It should
be a 32-bit unsigned integer on the target platform. Shown above
is a typical definition for most architectures.

### <structname>HttpdPair</structname>



```
struct HttpdPair
{
  const char   *mpKey;
  const char   *mpValue;
}
```



This struct is used to store name/value pairs, such as
HTTP or MIME headers. provides a method to search a sorted series of
HttpdPairs.

### <type>HttpdIpAddress</type>



```
typedef unsigned long HttpdIpAddress;
```



Provides a binary representation of an Internet Protocol
address.




This type definition may vary from one target platform to
another. The POSIX abstraction layer
definition is shown here.



To reference the local IP stack, the constant
HTTPD\_LOCALHOST can be used. This constant
evaluates to a value of HttpdIpAddress which may be
used to initialize or compare (for equality only) another variable
of type HttpdIpAddress.

### <type>HttpdIpPort</type>



```
typedef unsigned short HttpdIpPort;
```



Provides a binary representation of a TCP/IP
port number.




This type definition may vary from one target platform to
another. The POSIX abstraction layer
definition is shown here.

### <type>HttpdProtocolVersion</type>



```
typedef unsigned short HttpdProtocolVersion;
```



Used to encode HTTP version specifications, for
purposes of comparison and matching appropriate responses to
requests made via a particular version. Predefined constants
exist for the HTTP versions in use at the time
of this writing, as described in .
Version comparisons can be made through use of the standard
numerical comparison operators. can
be used to generate a HttpdProtocolVersion
representation of an ASCII version string.

**Predefined <type>HttpdProtocolVersion</type> Constants**

| Constant Name | HTTP Version |
| --- | --- |
| HTTPv09 | HTTP/0.9 |
| HTTPv10 | HTTP/1.0 |
| HTTPv11 | HTTP/1.1 |







# Porting and Integrating Seminole

## Introduction



Seminole is useable as a standalone webserver, but its primary
purpose is to serve as one component of a whole embedded system.
To that end, Seminole is provided with considerable support
structure intended to ease its integration into an existing project
environment. In particular, Seminole has:

* A generalized, modular build system
* A clear separation between portable and non-portable code

As a result of these attributes, implementors will hopefully have
more time to spend on their real goals rather than struggle with
integration problems.



This section discusses the Seminole build system and portability
layers in further detail.

## The Seminole Build System

### Overview



Like the rest of Seminole, the build system is oriented towards
embedded systems developers. Using the build system in Seminole is
completely optional. If your project has a radically different
build system from what Seminole offers, it can be used instead
with little effort. The major features of the Seminole build system
are:

* The compilation tools and build environment are easily changed.
* Multiple targets are easily selected and built.
* The built files for each target are isolated so one can have
  Seminole built for a variety of targets at the same time.

The Seminole build system uses portable make files that are
generated by a Perl script. These makefiles recursively descend the
directory tree and build Seminole for a specific target. The
results of the build can then be used for linking into a larger
embedded systems project in any way that is convenient for the
project.



There are two main variables that configure the build system: the
port and the target. The
target is a particular runtime environment, for
example, POSIX. The port
determines the tools used to compile Seminole as well as a
particular target.

### Performing a Build



The first step is to configure Seminole for a particular port and
target. This can be done in several ways, depending on your
`make` program. Most UNIX-like `make`
programs allow variables to be overridden on the command line.
The default values for the port and target are assigned in the
`mkdefs` file located in the top-level
directory. The variables are named PORT and
TARGET. The file should be edited to reflect
the appropriate target and port. Valid combinations of
PORT and TARGET are listed
in .

**Supported Build Configurations**

| PORT | TARGET | Platform |
| --- | --- | --- |
| Linux | POSIX | GNU/Linux with GCC |
| OpenBSD | POSIX | OpenBSD with GCC |
| Solaris2 | POSIX | Solaris 2 with GCC |
| Irix | POSIX | Irix with MIPS ProC |
| MSVC | Win32 | Windows NT with Microsoft Visual C++ |
| Tornado\_win32 | VxWorks | Tornado on Windows NT |

Other toolchains can be added by examining the files in the
`ports` directory and creating
new port description files. A new target is added by creating the
appropriate system interface linkages in the `src/targets` directory. A skeletal
VxWorks target is
provided but cannot be used out of the box because
of the differences in the distributed versions of the VxWorks environment.



After configuring `mkdefs`, the next step is to
generate the real makefiles from the templates. To do this, issue
the following `make` command (for most
`make` programs):



`make deps`



This step only has to be performed when the
PORT or TARGET settings are
changed. To build Seminole, the default target of
all should be used. This is accomplished,
typically, with the following command:



`make`




For a PORT of `MSVC`, the make command
should be written as follows:



`nmake /f Makefile.win32 targets`



It is recommended that your PATHEXT environmental
variable also contain the suffix `.pl` so that the
various perl tools (such as ) can be invoked
without needing their extension.



When complete, the results will be in `built/$(PORT)-$(TARGET)`. The header
files needed by the client application are placed in `include` and the libraries needed are
placed in `lib`. In addition,
most ports provide a standalone binary that can be used to verify
the build of Seminole.



After building Seminole for the first time, one should be verify
that the resulting libraries are functional. When targetting a
POSIX (or more generally, UNIX-like) target, this can be done by
invoking the Seminole executable.



The `bin/shttpd` program takes at a minimum of
two arguments. The first argument is the name of the server. A
port number can optionally be specified with a
`:` following the server name (for
example,
`toaster.example.net:8080`) Each
additional argument represents a mapping from
URL namespace to filesystem namespace. For
example, assuming `/content/public` is a valid directory,
an argument of `/=sys:/content/public`
would map the root of the Seminole webserver onto the files within
`/content/public`. Additional
mappings can follow the first one.



Mappings that begin with the `sys:` prefix are mapped
to the native file system of the operating system. Another option is
to use the `pkg:` prefix. This associates the filename
following `pkg:` with being a ROM filesystem image
(generated with the SCPG tool).



### Starting the Seminole Executable



```
shttpd toaster.example.net:8080 /=pkg:/content/public.dat /logs=sys:/var/logs
```



If no path mappings are specified (just a hostname and port) then
the `shttpd` looks for a file called
`semweb.pkg` in its current working directory. If found
this file is then mapped as the main web content. The build system builds
an example `semweb.pkg` in the
`bin` directory from example content.



Once proper operation is verified with a web browser, you have
successfully built Seminole.




On Win32, Seminole will not work properly unless the path after the
`sys:` contains an absolute path and drive letter.
It is acceptable (and recommended) to use the forward slash
`/` as a path separator under Win32.

## Operating Environment Abstraction Layers

### Introduction



Seminole is designed so as to provide a clear division between
portable and non-portable code. Non-portable mechanisms are
abstracted into particular classes to insulate the rest of
Seminole from them. A reference implementation of the
non-portable classes is included with the Seminole distribution,
and is suitable for POSIX systems with or
without threads. A template implementation for VxWorks is included, but requires
some degree of modification to produce a functional whole. In
total, the following classes compose the non-portable parts of
Seminole:

* HttpdOpSys
* HttpdDirectory
* HttpdFile
* HttpdFileInfo
* HttpdSocket



One type of operating system service abstracted herein is likely to
be of particular interest to embedded systems programmers: memory
management. Since all such services are obtained through the
HttpdOpSys class, it provides a convenient
bottleneck at which to constrain memory usage, if desired.
Similarly, thread creation overruns can be managed at the source,
or any other limited resource in need of controls or limits.



Another place where operating systems differ widely is in their
support of networking models. Within Seminole, these differences are
nominally abstracted within HttpdSocket,
but its public semantics do resemble those of
BSD sockets. While it's conceivable that a
given network API could be so foreign to the
current interfaces as to make a faithful implementation of
HttpdSocket impossible, hopefully the
general case will be simpler. On any platform offering the
sockets interface, porting the provided
HttpdSocket implementation ought to require
little or no modification. Other interfaces supporting at least
the general concepts of addressable communications endpoints and
bi-directional data flow should be capable of abstraction within
HttpdSocket. If a given plaform's
interface does not support byte-oriented I/O,
some adapation will be required in the
ReadN() and WriteN()
methods.

### Adding New Abstraction Layers



The process of porting Seminole to a new target or host platform
generally involves one or both of the following steps:

* Create a new build framework definition file in `ports/`, named after the host
  environment, and populate it with appropriate
  `make` meta-commands and variables to carry out
  the Seminole build process.
* Implement native versions of abstraction layer classes and
  associated glue, located in a directory named after the new
  target (resident within `src/targets`). These consist of
  HttpdOpSys, the file I/O classes
  (HttpdFile,
  HttpdFileInfo, and
  HttpdDirectory), and the network
  abstraction layer, HttpdSocket.

However, this process is not nearly as daunting as it may sound.
Customization of the build environment is discussed earlier in
this chapter; this section will concentrate on the second of the
tasks mentioned above, the adaptation of Seminole's
OS abstraction layer to a new type of target.



Seminole is shipped with three pre-existing abstraction layers, one
for POSIX-like systems, one for Win32, and one for
VxWorks. These layers can
be copied and adapted to new targets, perhaps with very little
modification necessary (depending of course upon the architecture
in question). Unless one is intimately familiar with the existing
target implementations and thus has the confidence to start from
scratch, it is highly advised to work from a template.



Essentially, the job of the abstraction layer implementor is to
rewrite the classes mentioned earlier in this section, keeping to
the public interfaces published in the Programmer's Manual. The work involved
in porting each method is highly dependent on the nature of the
new target and what services it offers to applications.



Other than the interfaces provided by the abstraction layer
objects listed previously, a number of C preprocessor definitions
exist which serve to activate certain extra features (to conserve
code space when necessary) or to take into account capabilities
offered by the target architecture. In some cases one will need
to adjust these definitions depending on services offered by the
new OS abstraction layer. The currently used
definitions, and where they ought to be set, are listed in . Alternatively, preprocessor
symbols can be defined as compiler arguments in the
CFLAGS variable of the `ports/` file in question (e.g.,
`-DHTTPD\_INC\_MODIFIED\_SINCE`).

**Common Preprocessor Symbols**

| Symbol | Location | Meaning |
| --- | --- | --- |
| `HTTPD\_HAVE\_REENTRANT\_LIB` | `src/targets/target-name/sem\_sys.h` | Defined if using a reentrant C library |
| `HTTPD\_INC\_MODIFIED\_SINCE` | `src/seminole.h` | Defined if `If-Modified-Since:` header support is desired |
| `HTTPD\_INC\_PERSISTENT\_CONN` | `src/seminole.h` | Define this to include support for persistent connections. |
| `HTTPD\_INC\_DIRECTORY\_LISTS` | `src/seminole.h` | Defined when directory indexing support is desired |
| `HTTPD\_INC\_LZRW1KH\_COMPRESSION` | `src/seminole.h` | Defined when the LZRW1/KH (codepoint `1`) is to be supported by the ROM file system |
| `HTTPD\_INC\_LZARI\_COMPRESSION` | `src/seminole.h` | Defined when the LZARI (codepoint `2`) is to be supported by the ROM file system |
| `HTTPD\_AVOID\_LINGER` | `ports/PortName` | Define if `SO\_LINGER` does not work correctly on your targets TCP/IP stack |
| `HTTPD\_MAX\_HEAP\_USAGE` | `ports/PortName` | If defined this places a hard limit on the amount of memory Seminole will use. Attempts to keep more than this amount (in bytes) allocated will result in memory allocation failures that Seminole will handle gracefully. This limit is enforced in the HttpdOpSys interface which may be user supplied (and thus, not posess this feature). |
| `HTTPD\_MAX\_THREAD\_USAGE` | `ports/PortName` | If defined this places a hard limit on the number of threads that Seminole will spawn. This limit is enforced in the HttpdOpSys interface which may be user supplied (and thus, not posess this feature). |
| `HTTPD\_MAX\_WAIT\_FREE\_TASK` | `ports/PortName` | If defined, `HTTPD\_MAX\_WAIT\_FREE\_TASK\_INCR` and `HTTPD\_MAX\_THREAD\_USAGE` must also be defined. If both these symbols are defined then Seminole will wait for up to `HTTPD\_MAX\_WAIT\_FREE\_TASK` milliseconds (in increments of `HTTPD\_MAX\_WAIT\_FREE\_TASK\_INCR` milliseconds) for the number of running threads to go below `HTTPD\_MAX\_THREAD\_USAGE`. This limit is enforced in the HttpdOpSys interface which may be user supplied (and thus, not posess this mechanism). |

Additionally, the provided POSIX target layer
makes use of a few preprocessor symbols which may be relevant in
adapting it to new POSIX variants. These are
listed in , and may be set in
`src/targets/POSIX/sem\_sys.h`, or in a
`ports/` file as described previously.

**<acronym>POSIX</acronym> Preprocessor Symbols**

| Symbol | Meaning |
| --- | --- |
| `HTTPD\_USE\_FORK` | Define this to use fork() rather than POSIX threads |
| `HTTPD\_USE\_SINGLE` | Define this to cause Seminole to have only one thread of execution; each Fork()'ed function runs to completion from the caller. Mostly this is used for debugging. |
| `HTTPD\_USE\_POLL` | The poll() system call is far more efficient than the select() system call. If your system supports poll() then this symbol should be defined to make use of it. |

Seminole also has some parameters that, in the interest of efficiency,
are defined at compile time in `src/seminole.h`.
The defaults are normally adequate although they may be changed for special
circumstances.

**Compile-time constants**

| Symbol | Meaning | Units | Default Value |
| --- | --- | --- | --- |
| `HTTPD\_MAX\_MIME\_ENTRIES` | The maximum number of name-value pairs on an incoming request. | Object count | 48 |
| `HTTPD\_MAX\_INPUT\_LINE` | The maximum lenght of a line on an incoming request. | Byte count | 512 |
| `HTTPD\_XFER\_BUF\_SIZE` | The size of a transfer buffer used when sending content to the client. | Byte count | 128 |
| `HTTPD\_SINK\_BUFFER\_SIZE` | The size of the data buffers that uses to keep track of dynamically generated content. | Byte count | 512 |
| `HTTPD\_FIRST\_TIMEOUT` | The amount of time to wait after the establishment of a TCP connection for the first line of the first request. This timeout serves two purposes. First, it serves to prevent persistent connections from lasting indefinitely. Second, it functions as a denial-of-service attack recovery mechanism. | Seconds | 160 |
| `HTTPD\_MIME\_TIMEOUT` | The amount of time to wait after a request line is received for the transmission of the MIME name-value pairs. Unlike `HTTPD\_FIRST\_TIMEOUT` expiration of this timer would more likely indicate a network or protocol error rather than an overloading condition. | Seconds | 30 |
| `HTTPD\_HCLOSE\_TIMEOUT` | This is the amount of time to allow the TCP connections managed by Seminole to exist in the `FIN\_WAIT\_2` state. | Seconds | 3600 |
| `HTTPD\_MAX\_REQUESTS\_PER\_CONN` | This is the maximum number of requests that can be processed on a single TCP connection. Even if the `HTTPD\_FIRST\_TIMEOUT` is not exceeded the maximum number of requests can never be exceeded. | Request count | 5 |






# Extending Seminole

## Introduction



For programmers used to the functionality offered by
HTTP servers such as
Apache, Seminole's sparse feature-set
and intimate API may seem like liabilities.
Embedded systems programmers, on the other hand, will recognize
those attributes as its greatest strengths. However, since it is
neither possible nor desireable to predict every application which
will incorporate Seminole, extending Seminole's functionality is a
natural requirement in most cases. This chapter attempts to answer
basic questions implementors are expected to raise, and provide a
starting point to begin making changes in a logical way.



As discussed in the introductory sections of this manual,
Seminole's design is quite modular. Great care was taken to
abstract mundane protocol issues and hide irrelevant complexity
within a set of clean interfaces. For these reasons, the
difficulty of adding code to Seminole ranges from trivial
(adding handlers or tweaking isolated routines) to slightly
involved (porting the environmental abstraction layers to a
radically different system, or heavily altering a core class).

## Adding Handlers

### Basics



By far the easiest way to extend Seminole is by adding new
handlers. In many cases, the combination of a few custom handlers
with the utility classes provided out of the box are sufficient to
successfully integrate Seminole into your application or system.



As discussed briefly in the first chapter, Seminole services
incoming requests by calling each registered handler until one
willing to service the request is found, or all handlers have
declined. When handlers are instantiated during Seminole's
initialization, one of the constructor arguments represents a
URL-space prefix used to discriminate requests
for which that handler is responsible. The handler chain
maintained by Seminole is sorted in decreasing prefix order, such
that the longest match for any given request will always be taken.



Two handlers are provided with Seminole because of their common
necessity; the HttpdRedirector class
provides for HTTP redirections, and the
HttpdFileHandler class implements a
POSIX filesystem reader suitable for providing
file service through Seminole. Both classes are fully documented
in the preceding chapters.



All Seminole handlers are derived from the abstract
HttpdHandler class, which provides
appropriate linkages for the handler chain as well as any common
handler methods. Classes derived from
HttpdHandler must provide their own version
of the virtual method Handle(),
which serves as the primary entry point and request dispatch
routine for a handler. Needless to say, in threaded environments,
multiple instances of a given handler may be processing requests
simultaneously.

### Conventions



Most conceivable types of handlers will need to follow certain
conventions. Since they must be registered with a certain
URL prefix, and the checking of each request's
URL takes place within every handler (until a
handler dispatches the request), it is necessary for each installed
handler instance to know its own prefix. The prefix is given as a
constructor argument when the handler object is instantiated, and
subsequently used to populate the member
mpPrefix (inherited from
HttpdHandler). Care should be taken in
deciding how to do this; if the implementor can be certain that the
pointer passed into the constructor will remain valid throughout
the handler's lifetime, then a simple assignment will suffice.
Otherwise, a call to StrVCat() (or anything else
allocating dynamic storage) may be appropriate, as shown in ).



mpPrefix is used by
the IsMe() method (also inherited from
HttpdHandler) to determine whether a request
is appropriate for the calling handler. Typically the first thing
done in each handler's Handle() is a call to
IsMe(), passing a pointer to the current
request being examined by Handle(); if the
return value is `NULL`, then there is no further
work to be done, and Handle() returns
false, indicating that Seminole should
continue to traverse the handler chain looking for a better
candidate. Otherwise, IsMe() returns the
request path with the prefix portion removed (so in the case of a
handler registered to service
`/abc/def`, the handler-specific
portion of `/abc/def/ghi` would be
`/ghi`). Note that there are
certain scenarios where the longest match according to
IsMe() is not, in fact, the most desireable.
For example, given the URL
`/productlogo.jpg`, with handlers
installed on the prefixes `/` and
`/product`, requests for
`/productlogo.jpg` would actually
be accepted by the handler registered on
`/product`, which in this case is
unlikely to be the intended behavior. For these situations, the
IsMyPath() method is provided in
HttpdHandler. The calling conventions are
the same, except that IsMyPath() takes a
second argument, a const char specifying the path
delimiter (which is usually /, but the option is
left to the implementor). IsMyPath() is
somewhat more discriminating; it checks the request path and
ensures that prefix actually maps to one segment in a hierarchical
URL rather than merely a matching substring of a
path belonging to another handler. Thus, in the previous example,
since `/productlogo.jpg` does not
contain `/product` as a path
segment (as a URL like
`/product/info.html` would), that
handler would receive a `NULL` return value from
IsMyPath() and allow the succeeding handlers
to pick up the request. The typical scenario in which this problem
might be encountered is serving files from a hierarchical
filesystem, but many other possibilities exist. Both interfaces
are provided for flexibility, and they are almost equivalent in
terms of processing cost.



Once the question of acceptance or rejection is settled, the
handler is responsible for processing the request in its entirety;
after Handle() returns, the client network
connection is shut down with no further work done.



### A Skeletal Handler



```
class NewHandler : public HttpdHandler
{
  // some public data members
public:
  NewHandler(const char *p_prefix);
  virtual ~NewHandler();

  virtual bool Handle(HttpdRequest *p_request);
  // some public functions
};

// ...

NewHandler::NewHandler(const char *p_prefix)
{
  mpPrefix = HttpdUtilities::StrVCat(p_prefix, (char *)0);
}

NewHandler::~NewHandler()
{
  HttpdOpSys::Free((char *)mpPrefix);
}

// ...

bool NewHandler::Handle(HttpdRequest *p_request)
{
  const char *p_req_path = IsMe(p_request);

  // or perhaps this instead, if we're worried about the IsMe()
  // ambiguities mentioned above:
  //
  // const char *p_req_path = IsMyPath(p_request, '/');

  if (p_req_path != NULL)
  {
    // this request is a match.

    // perform some processing...

    return(true);
  }
  else
   return (false); // this request doesn't match our prefix.
}
```

### <acronym>CGI</acronym> Processing



Most non-trivial handlers needing to accept input from a dynamic
source will need to use the Common Gateway Interface,
CGI. By making use of the provided
HttpdCgiParameter class, handler
implementors can quickly take care of retrieving
CGI input and concentrate on their real work.



CGI permits an arbitrary number of name/value
pairs to be passed to an HTTP server, either as
part of the URI (known as
URL-encoded parameters) or as request data via
the `POST` method. handles `POST` data, and expects a pointer to the
current HttpdRequest. parses parameters encoded in a
URI string, and expects a string pointer to
same. In either case, the parsing method returns a pointer to a
HttpdCgiParameter object representing the
start of a chain. This chain is a singly linked list with each
node containing the name and value (specifically, an
HttpdPair member called mPair) of
each parameter found. The mpNext member serves
as a pointer to the next HttpdCgiParameter,
or `NULL` if the end of the chain has been reached.



shows a chunk of code that might be
found in a custom handler. In this simple example, we can accept
up to three URL-encoded arguments, named
foo, bar, and
baz. Each of these in turn is used to set
integer variables in the handler, and presumably to control
behavior somewhere else. If the arguments were to be passed via
the HTTP `POST` method,
one need only call instead with a
pointer to the HttpdRequest being handled.
In all other respects the example would be the same.




### Parsing <acronym>CGI</acronym> Parameters



```
// ...

int foo = 0;
int bar = 0;
int baz = 0;
HttpdCgiParameter *paramhead, *paramcur;

// ...

// Retrieve all the CGI parameters that were encoded in our URI,
// previously saved into *p_uri by Handle().

paramhead = paramcur = HttpdCgiParameter::ParseUriString(p_uri);

if (paramhead != NULL)
{

  // If we're here, then we must have gotten something.  Iterate
  // through the parameter list.

  while (paramcur != NULL)
  {

    // We only care about foo, bar, and baz.  Other parameters
    // are ignored (a real handler might throw a syntax/usage
    // error instead).

    if (strcmp("foo", paramcur->mPair.mpKey) == 0)
    {
      foo = atoi(paramcur->mPair.mpValue);
    }

    if (strcmp("bar", paramcur->mPair.mpKey) == 0)
    {
      bar = atoi(paramcur->mPair.mpValue);
    }

    if (strcmp("baz", paramcur->mPair.mpKey) == 0)
    {
      baz = atoi(paramcur->mPair.mpValue);
    }

    // Follow the forward link to the next parameter.
    paramcur = paramcur->mpNext;
  }

  // All done, so free the parameter list.
  // It's important that the *head* of the list be freed, obviously.

  HttpdCgiParameter::FreeList(paramhead);

}

// ...
```







# Using the SCPG Tool

## Introduction



SCPG runs on the development host and compacts
content from the filesystem to form a single binary image that can be
served from the embedded host's ROM filesystem. The
term ROM filesystem is really a misnomer, because the
content package can actually be stored anywhere as long as it can be
accessed as a . Optionally,
SCPG can even compress certain components of the
content so that it takes less space. The data source is then interpreted
by a object.



SCPG is written in Perl but calls
upon other tools for certain things (such as compression). In addition
to the main tool, other tools such as are provided that can be useful for dealing with the content package
after it's assembled.

## Usage



When Seminole is built, SCPG is placed in
`built/tools`.
It can be run from that directory and can (usually) locate all of
its required files from the path that it is executed in.



During the build process of the example binary a small content package
(called `semweb.pkg`) is built from the content in
the `src/example/html` directory.
The example `content.cfg` provides examples of most
options.



The following command-line options are accepted by SCPG:

**SCPG Command Line Options**

|  |  |
| --- | --- |
| `-h` | Show help and usage information for command line arguments. |
| `-v` | Verbose. Give a summary of the content as it is processed. |
| `-o` | Set the output filename. If this option is not specified, it defaults to `content.pkg`. |



If a filename is specified (without any option) it is taken to be
the input configuration file. If an input configuration filename is
not specified, SCPG defaults to `content.cfg` in
the current working directory.

## Input Configuration File Format



The format of the configuration file is similar to most
UNIX command line shells.
Tokens of one or more non-whitespace characters are separated by one
or more whitespace characters. Both single and double quotes may be
used to specify tokens containing whitespace. The beginning and
ending quoting characters must match. If single quotes are used,
then double quotes are ignored inside quoted strings. If double
quotes are used, then single quotes can be used inside a
double quoted string.



Comments are allowed. They are begun by the `#`
character and extend to the end of that line. Comments can begin at
any point in a line and terminate with the end of the line.



Within quoted strings, the backslash character can be used to escape to
certain special values. The following escape sequences are recognized:

**SCPG Escape Sequences**

|  |  |
| --- | --- |
| `\xXX` | This interprets the two characters following the `x` as a hexadecimal representation of the ASCII character. |
| `\{V}` | This extracts the environment variable named `V`. For example: `path \{HOME}/public\_html` |
| `\p` | This is the current process identifier of the SCPG process. Commonly used with the `vmfile` directive to specify a temporary working file. |
| `\s` | A space. |
| `\n` | An ASCII newline. |
| `\r` | An ASCII carriage return. |
| `\t` | An ASCII tab. |
| `\q` | A single-quote character. |
| `\d` | A double-quote character. |
| `\\` | A literal `\` character. |



In addition, lines in `content.cfg` which are in
the form of `name = value` will set the environment
variable called name to the value
value (taking into account any escape characters).
Double quotes are not recognized as special characters in the above
form. For example, this:

```
my_var = "This is in environ[]"
```

Would actually set the variable my\_var to the
string containing the double quotes and spaces. Even though quoting is
not relevant for setting environment variables, the escape sequences
defined above work on the left hand side and can be used to put
special characters into environment variables.



Lines in the configuration file that are neither blank nor comments
are interpreted as directives by SCPG.



The following directives are available:

**SCPG Configuration File Directives**

|  |  |
| --- | --- |
| `use` | Set or clears options and flags. One or more options may be listed on the command line following this directive. If the option is preceeded by a - then the option is disabled, otherwise it is enabled. Available options are listed in . |
| `mime` | Add an entry to the extension-to-MIME type mapping table. As SCPG processes the directory hierarchy it will try to guess the MIME type of any files that aren't explicitly given MIME types. The guess is done based upon the extension of the file. Each `mime` statement adds one or more extensions to a MIME type. For example, `mime text/html html htm hypertxt` would mean that files ending in `.html`, `.htm`, and `.hypertxt` are assumed to be have the MIME type `text/html`. More than one `mime` statement can be issued for each MIME type; each additional mapping is added to the list (the example statement could easily be written as three statements, one for each extension). |
| `mime\_map` | Specify an Apache-style `mime.types` file. This is an alternative to specifying the MIME mappings manually using the `mime` directive described above. If you have a `mime.types` file in the standard Apache format, then this directive causes it to be sucked in and thus populate the MIME mapping table. For example, `mime\_map /var/www/conf/mime.types` would read in the common MIME mappings from a standard Apache installation on an OpenBSD system. |
| `filter` | Specify a series of filters to apply to a specific MIME type. The first argument is the MIME type to trigger on. The second argument is the MIME type to actually encode the file as (this is what the HTTP client gets). Optionally, the output MIME type may be a `-` which means the input MIME type is the same as the output MIME type. The remaining arguments are all filter specifiers that are executed from left to right. See . |
| `encoding` | Specify the recommended encoding for a specific MIME type. The format of the ROM filesystem allows for different files to be encoded using different means. For example, some files may use a compressed encoding or perhaps a tokenized form. As with MIME types, SCPG tries to guess the correct encoding based upon a file's MIME type (of course, this can be overridden on a file-by-file basis). Its syntax is otherwise similar to the `mime` directive. |
| `path` | Specify the directories containing the root files for the package. Using the example of an average Apache installation (crunching a document root into a ROM filesystem): `path /var/www/htdocs`. More than one directory may be specified in this statement. In that case the content package contains the union of all the files in all the root paths. |
| `listing` | Specify the filename of the listing files. Each directory that is to contain actual files (not intermediate directories) must have an associated listing file. The listing file explicitly determines which files in a directory go into the ROM image (to avoid working files being mistakenly added). Listing files also allow MIME and encoding parameters to be overridden on a file-by-file basis. By default, listing files are called `content.lst` (one per directory). However, some people may wish to name them something else, such as `.content.lst` so that they are hidden files. This directive permits such a change. |
| `vmpath` | Specify the temporary working file name prefix. See for more information. |
| `define` | This statement is used to define new constructs (such as encodings) to SCPG. The first argument to `define` is the type of the object to define. Subsequent arguments are depend on the type of construct. Further discussion of encoding types (for when the second argument is encoding) is found in the next section. Alignment is covered in its own section as well. |
| `script` | This statement is used to load Perl code into a special namespace (`ExternalScript`) within SCPG; somewhat of a plug-in. This is most useful for Perl-based filters. See . |



**SCPG Configuration File Options**

|  |  |
| --- | --- |
| `subdirs` | Setting this option will include additional information in the ROM image so that directory listings can be constructed. By default, `subdirs` is disabled to save image space. |
| `bad-filter-error` | Normally if a filter does not complete successfully construction of the content package is aborted and an error is returned. If this option is set and a filter fails, it is just skipped and processing continues normally. |

## Virtual Memory Files



SCPG needs several temporary files when building
the content package. Tempoary files are used to represent the partially
constructed content package as well as for the various stages of
content preprocessing.



The names of these temporary files begin with a prefix that is
specified with the `vmpath` command. This setting
should point to an appropriate place for storing temporary files.
As a convention it should end in a period and SCPG
will append unique strings to this path when constructing temporary files.



This parameter typically defaults to something sane. On UNIX systems
it defaults to `/tmp/vmXXXX.`. On Windows
it defaults to `c:\temp\vmXXXX.`. Where
`XXXX` is replaced with the process id of
SCPG. If the environment variable
`TEMP` is set then that overrides the default
directory (but not the filename). Optionally this prefix can
point to a RAM disk to increase performance if one of sufficient
capacity is available.

## Filters



SCPG allows preprocessing to be done on content
before it is packaged. For each possible MIME type
one or more filters may be run on the input. The output of each filter
is passed as the input to the next in succession. After all filters
have been applied to a file the MIME may optionally
be changed and the file is passed to the appropriate encoder.



Filters are specified with the `filter` keyword and
attached to a specific MIME type. The following
are the built-in filters:

**SCPG Filter Types**

|  |  |
| --- | --- |
| `html-squish` | This filter should only be applied to HTML (or similar files). It removes redundant whitespace when possible to shorten the final content length. This reduces storage requirements and transmission time of the file. For a further reduction in storage the file can also be encoded with a compressor. This encoding can optionally take an argument of `keep-comments` to prevent removal of HTML comments. |
| `external` | This represents a filter operation that is performed by an external program. The supplied argument is the operating system command to run. If the argument to this filter contains the string `\_\_input\_\_` and `\_\_output\_\_` then those strings are substituted with the input and output file names of the filter, respectively. Otherwise the external filter is given its input on standard in and the output is read from standard out. |
| `perl` | This filter relies on the fact that SCPG is written in Perl. Using code loaded with the `script` keyword, subroutines in that code can be called. If the subroutine returns true the filter operation is considered successful, otherwise failure is assumed. |



The `external` filter can be quite useful for quick
transformations using UNIX
tools such as `tr`. For example, to remove all of
the `$` from a document, use the following filter rule:
`filter text/html - "external:tr -d '$'"`



The `perl` filter is quite powerful because all of the
constructs of Perl are available for processing
content. The syntax of the `perl` filter argument is
similar to that of normal Perl subroutine calls:
`perl:mysub(1,2,foo)`
The above filter argument would result in a call
to an included subroutine called `mysub` with four arguments.
The first argument is always passed in by SCPG
and is a reference to a hash that contains the following members:

**SCPG Perl Filter Hashref Contents**

|  |  |
| --- | --- |
| `input\_file` | This is the name of the input file, which is also opened for reading with a handle of `INPUT`. |
| `output\_file` | This is the name of the output file, whic is also opened for writing with a handle of `OUTPUT`. |

## Encoding Types



As briefly described in the previous section, the
`define` directive can be used to add new
encoding types. This section describes the particulars of how
SCPG implements encoding.



By default, there is encoding type predefined by
SCPG: `stored`.
This is the most basic encoding method. The content is stored
in the ROM image as is. This is
the most efficient encoding in terms of speed but the least efficient
in terms of space. In fact, on some operating systems that map the
ROM package into the address space a direct send
to the TCP/IP stack can be performed without any
copying overhead.



However, other encodings can be established by use of the
`define` directive. Seminole supports a simple
compression scheme based upon the LZRW1/KH algorithm that has been
floating around the net for some time. Seminole also
supports a more efficient (but slower) compression engine based on
LZ with arithmatic coding. The compressors are bundled as helper
applications compiled during the normal Seminole build.
A description of how to add the compressors as encoding types will
be illustrated below.



The initial part of an encoding type definition in the input
configuration file is `define encoding`. After
`encoding`, the next argument is the symbolic name by
which the encoding is known to SCPG with the ID
number used by Seminole to decode the data in parentheses.



Following the symbolic name and ID is the encoding access method.
Currently, all encodings are accessed as external helper
applications signified by the argument `helper`, but
this argument gives room for future expansion.



The arguments following the access method are the command and arguments
to execute. Certain tokens are replaced during execution of the helper:

**SCPG Encoder Symbols**

|  |  |
| --- | --- |
| `\_\_is\_ascii\_\_` | Set to either the string ascii or binary depending on whether the input file's MIME type requires any format conversion. |
| `\_\_source\_file\_\_` | This is expanded to the name of the input file that is to be used as the source of data. |
| `\_\_output\_file\_\_` | This is the name of the file that the encoded data should be written to. This file should be opened in binary append mode as there may be existing data that can not be clobbered in the file. |



For example, to attach the supplied compression helper app to
encodings called `lzrw1kh` and `lzari`,
you can add the following directives to your input configuration file:
`define encoding lzrw1kh(1) helper lzrw1kh_compress 16384  \
                                               __source_file__ \
	                                       __output_file__

     define encoding lzari(2)   helper lzari_compress   16384  \
                                               __source_file__ \
                                               __output_file__`



The number in parenthesis after the encoding name is the codepoint
that is used to reference the encoding in the runtime portion of
Seminole. It is important that the numbers always are associated
with the correct encoding. It is correct to define two
`lzari` encodings with different block sizes as long
as the code point is always 2.



The first parameter to compressor (`lzrw1kh\_compress`
or `lzari\_compress`), `16384`, is the
block size that the tool tries to compress with. There is a fixed
amount of overhead per compressed block, however; the larger this value,
the more memory is required by Seminole during decompression of the
file.



The compression helpers also need to
know the native size of an unsigned short (as represented by
HTTPD\_USHRT\_SZ in `seminole.h`)
as found on the hardware running Seminole. This is done by setting an
environment variable named HTTPD\_USHRT\_SZ to the
value that Seminole on the target will be using. For example:
`HTTPD_USHRT_SZ = 2`
The special value of host will also work in this
context to signify that the value used should be that of the host
currently running SCPG (for non-cross-compiled
configurations).

## Alignment



For efficiency reasons, it is often desirable to align content on specific
addresses. This can be especially true of certain kinds of flash memory.
Alignments can be specified either globally or on a per-mime-type basis.



To define an alignment specific to HTML pages of 16 bytes, for example,
add the following to the configuration file:
`define alignment text/html   16`



To define an alignment for all content that does not have a specific
alignment of 8 bytes, the following may be added to the configuration
file:
`define alignment * 8`




An alignment of 0 means no alignment. This can be used to override a
default alignment to not align various infrequently used MIME types.




Currently, no attempt is made to optimize content by placing files with
larger alignments first. It is expected that some common sense is used
when assigning alignments.

## Listing File Format



After setting up an appropriate input configuration file, the only
remaining step is to create listing files in each of the subdirectories
beneath the directory named by the `path` directive.



The format of a listing file is straightforward. In the simplest case,
it is line-by-line listing of filenames. For example:
`order.html
    pizza.html
    sandwich.html
    frootloops.html`
The same escape sequences defined in are allowed in filenames placed in the
listing file.



However, an optional override block may follow the filename. For
example, let's assume that a directory contains a
`tar.gz` file. In that case, you would
like to override the default MIME type (unless you
can give SCPG a hint to guess the correct type based
on the extension).



To do this, the listing file might appear as follows:
`index.html
    file.tar.gz     [x-application/octet-stream]`



In addition, assuming we wanted to use a different encoding type
(`lzrw1kh`, for example) we could specify both
overrides as follows:
`index.html
     download.html     [x-application/octet-stream:lzrw1kh]`



Or, optionally, we could specify the compressed encoding for
`index.html` and leave
`download.html`'s encoding alone:
`index.html        [:lzrw1kh]
     download.html     [x-application/octet-stream]`



It can become tedious to place every file in the listing file.
SCPG allows filename globbing with a slightly
different syntax than usual:
`GLOB *.html [:html-squish]`
In this case, SCPG would suck up all of the files
that match the pattern `\*.html` and apply the
`html-squish` encoding to them. Of course, the
default MIME type may be overridden. In which case,
it applies to all of the files:
`GLOB *.html [text/super-html:html-squish]`
`GLOB` lines and regular filenames can be intermixed.
As with regular filenames, the pattern can contain escaped characters.







# Using the bin2c Tool

## Introduction



The `bin2c` tool is a simple utility that can be used to
take binary files and encode them as C arrays. This is mainly useful for
encoding content packaged with toolSCPG, which produces
a single binary file as output.



This is often the most efficient (and easiest) way to get content included
into an embedded system. The included data can be encapsulated as a
HttpdMemoryDataSource and passed to an instance of
fsRomFileSystem.

## Usage



When Seminole is built, `bin2c` is placed in
`built/tools`.



The following command-line options are accepted by `bin2c`:

**bin2c Command Line Options**

|  |  |
| --- | --- |
| `-o` | Set the output filename. This option is required. A usage message is generated if it is not set. |
| `-h` | If this option is specified, a header file is generated. The filename of the header file must follow this option. |

Anything else is taken to be the file name of a file to turn into an
initialized array and the corresponding symbol name to call that array
(see below).
More than one file may be generated in a single output file.



Typically, `bin2c` is used to encapsulate a
`content.pkg` file:



`bin2c -o content.c -h content.h website=content.pkg`



The above would generate a header and source file that define an array
called `website`. The header file would look similar to the
following:



`unsigned const char website[16384];`



Because the size of the array is included even in the header file, the size
of the file can be easily determined with a construct such as:

```
HttpdMemoryDataSource website_data(website, sizeof(website));
```



# Credits



# Legalese



Seminole's license was inspired by, and to some degree copied from,
the MySQL license.



Seminole is distributed under slightly modified terms of the GNU
General Public License (GPL).



In general, a commercial Seminole license is required under the
following circumstances:

* You link a non-free program with code from Seminole. For
  example, you utilize Seminole as a control mechanism in your
  embedded system product running VxWorks, or add non-free
  extensions to Seminole. Under the standard provisions of the
  GPL, these examples would be violations unless
  all the components became free software. Purchasing a commercial
  license means that this will not happen.
* You are distributing a commercial product or application which
  only functions properly with Seminole, and Seminole is shipped
  with the product or application. This is viewed as a less
  sophisticated form of linking, and hence requires a commercial
  license.
* You are distributing Seminole without providing source code.

Even if your usage of Seminole is not covered by the above
categories, you can still contribute to the project by purchasing a
commercial license or support services.



If you're not sure whether a given scenario requires a commercial
license, we encourage you to contact us via email to make a
determination. Such questions can be mailed to
shttpd-general@conman.org.



# Getting Help



First, before looking for help elsewhere, please re-read the
provided documentation (probably the Programmer's Manual you're reading now),
and make sure your question isn't answered already. We make a
fairly significant effort to produce high quality, comprehensive
documentation, but you can't benefit by that unless you read it.
In the same vein, if you discover documentation errors or find that
anything that is unclear, please let the project know and it will
be fixed.



If the documentation still doesn't help, it's worth repeating the
old adage that the ultimate documentation is the source code
itself. Seminole's code is generally well commented and easy to
follow, and its small size allows complete comprehension.



Finally, the Seminole project team operates a World Wide
Web site at 
http://www.conman.org/software/seminole/,
which contains frequently-asked questions as well as pointers to
other informational resources. A bug report submission mechanism
is also available.



The project's resources are very limited, but we will also answer
questions mailed to shttpd-dev@conman.org on a
time-available basis. Please send specific questions with all
the information appropriate for your situation; if we cannot make
sense of your problem at all because of insufficient data, we
unfortunately may have to ignore it.



If you need a more consistent level of support, commercial
arrangements or consulting services may be a possibility. Please
see the project's web site for further information, or send email
to shttpd-general@conman.org.




This manual was produced using Emacs in
`psgml` mode. Processing was performed
using OpenJade and
DSSSL
DocBook
stylesheets. Final processing for the on-line version was done with
scripts written in Perl.



Seminole itself was developed and tested on a variety of operating
systems, including OpenBSD and Linux. The chief C++ compiler
used was GCC. And of
course, the primary ingredient of any software project:
alcohol.