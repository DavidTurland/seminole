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