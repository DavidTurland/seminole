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