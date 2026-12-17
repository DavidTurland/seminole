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