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