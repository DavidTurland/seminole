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