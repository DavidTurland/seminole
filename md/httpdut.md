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